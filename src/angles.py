"""Optional subset of the current stills cameras."""
import sys,runpy
from pathlib import Path
sys.argv[-2:]=['selected','south','overhead','side','below','aerial','west','north','library','parcel',*sys.argv[-2:],'12']
runpy.run_path(str(Path(__file__).with_name('stills.py')))
