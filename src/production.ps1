param([string]$Blender='C:\Program Files\Blender Foundation\Blender 5.3\blender.exe',[int]$Samples=8)
Set-Location (Split-Path $PSScriptRoot)
foreach($campus in @('Huguo','Jiuguhu')){
 $count=if($campus -eq 'Huguo'){$Samples}else{12}
 if (Test-Path pause.request) {break}
 & $Blender -b "$campus.blend" -t 14 --python-exit-code 1 -P src/render.py -- reel 100 $count *>> "review/$campus-full.log"
 if ($LASTEXITCODE -ne 0){Get-Content "review/$campus-full.log" -Tail 12;exit 1}
}
Get-ChildItem reel -Filter '*.jpg' | Measure-Object
