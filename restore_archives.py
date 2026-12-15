"""Reassemble the two raw archive parts and verify the SCCTI backup."""

import argparse
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "SCCTI_4K.zip"
PARTS = [
    ("SCCTI_4K.zip.001", "c94961d4c1f623f331af1d003825ee8173527688bd4a0135694aebb6e233035b"),
    ("SCCTI_4K.zip.002", "d0f408d24c05af40d007b7184cbd1b29b6d26c0f696d5d184a9c3d462fda1acb"),
]


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(4 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def combine(expected):
    for name, checksum in PARTS:
        path = ROOT / name
        if not path.is_file() or digest(path) != checksum:
            raise SystemExit(f"分卷缺失或校验失败，请重新下载 {name}")
    merged = hashlib.sha256()
    with ARCHIVE.open("xb") as target:
        for name, _ in PARTS:
            with (ROOT / name).open("rb") as source:
                for block in iter(lambda: source.read(4 * 1024 * 1024), b""):
                    target.write(block)
                    merged.update(block)
    if merged.hexdigest() != expected:
        raise SystemExit("合并文件校验失败，请检查下载的分卷和磁盘空间。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-all", action="store_true", help="校验全部备份文件")
    args = parser.parse_args()
    lines = (ROOT / "BACKUP.sha256").read_text(encoding="utf-8").splitlines()
    files = {line[66:]: line[:64] for line in lines}
    if not ARCHIVE.exists():
        combine(files[ARCHIVE.name])
    names = list(files) if args.verify_all else [ARCHIVE.name]
    failed = []
    for name in names:
        path = ROOT / name
        if not path.is_file() or digest(path) != files[name]:
            failed.append(name)
            print(f"缺失或内容已变更  {name}")
    if failed:
        raise SystemExit(f"{len(failed)} 个文件未通过校验，已有文件均已保留。")
    print(f"已通过 SHA-256 校验，共 {len(names)} 个文件。")


if __name__ == "__main__":
    main()
