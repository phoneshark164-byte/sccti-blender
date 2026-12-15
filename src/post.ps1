param([string]$Blender,[string]$Python,[string]$FFmpeg)
Set-Location (Split-Path $PSScriptRoot)
$ErrorActionPreference='Stop'
while(-not (Test-Path 'reel/4608.jpg')){
 $last=Get-ChildItem reel -Filter '????.jpg' | Sort-Object LastWriteTime | Select-Object -Last 1
 if ((Get-Date)-$last.LastWriteTime -gt [TimeSpan]::FromMinutes(8)) {throw 'Frame production paused.'}
 Start-Sleep -Seconds 15
}
& $Python src/encode.py $FFmpeg *> review/encode.log
if($LASTEXITCODE -ne 0){throw 'Check review/encode.log'}
& $FFmpeg -hide_banner -v info -xerror -nostdin -i Tongxin_4K.mp4 -map 0:v:0 -map 0:a:0 -map 0:a:1 -map 0:a:2 -f null NUL *> review/decode.log
if($LASTEXITCODE -ne 0){throw 'Check review/decode.log'}
foreach ($campus in 'Huguo','Jiuguhu'){
 & $Blender -b "$campus.blend" -t 14 --python-exit-code 1 -P src/stills.py -- resume stills 100 20 *> "review/$campus-stills.log"
 if($LASTEXITCODE -ne 0){throw 'Check stills render log'}
}
Get-Content review/decode.log -Tail 3
Get-Item Tongxin_4K.mp4 | Select-Object Name,Length
& $Python -X utf8 src/journal.py
if($LASTEXITCODE -ne 0){throw 'Journal'}
& $Python -X utf8 src/package.py *> review/delivery.log
if($LASTEXITCODE -ne 0){throw 'Check review/delivery.log'}
Get-Content review/delivery.log -Tail 1
