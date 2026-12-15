param([string]$Python='python',[string]$FFmpeg='ffmpeg')
$ErrorActionPreference='Stop'
Set-Location (Split-Path $PSScriptRoot)
& $Python -X utf8 src/book.py
if($LASTEXITCODE -ne 0){throw 'book'}
& $Python -X utf8 src/guide.py
if($LASTEXITCODE -ne 0){throw 'guide'}
& $Python -X utf8 src/film.py $FFmpeg *> review/encode31.log
if($LASTEXITCODE -ne 0){throw 'Review encode31.log'}
& $Python -X utf8 src/check31.py $FFmpeg *> review/check31.log
if($LASTEXITCODE -ne 0){throw 'Review check31.log'}
& $Python -X utf8 src/package31.py *> review/pack31.log
if($LASTEXITCODE -ne 0){throw 'Review pack31.log'}
Get-Content review/check31.log -Tail 2
Get-Content review/pack31.log -Tail 2
