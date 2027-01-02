$ErrorActionPreference = 'Stop'

# 复用 2026-12-30 那套本地 Android 工具链（JDK17 + build-tools 34 + android.jar）
$tools   = 'C:\Users\cuiwen\Doubao\chats\2026-12-30\new-chat\build_tools'
$bt      = Join-Path $tools 'bt\android-14'
$jar     = Join-Path $tools 'plat\android-34-ext12\android.jar'
$jdk     = Join-Path $tools 'jdk\jdk-17.0.2'

$root    = 'C:\Users\cuiwen\Doubao\chats\2026-12-31\new-chat'
$proj    = Join-Path $root 'android'
$html    = Join-Path $root 'zombie-garage-fps.html'
$outApk  = Join-Path $proj 'ZombieVillage.apk'

$env:JAVA_HOME = $jdk
$env:PATH = "$jdk\bin;$env:PATH"

$build = Join-Path $proj 'build'
Remove-Item -Recurse -Force $build -ErrorAction SilentlyContinue
New-Item -ItemType Directory -Force -Path $build | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $proj 'assets') | Out-Null
Copy-Item -Force $html (Join-Path $proj 'assets\index.html')

Write-Output '--- aapt2 compile'
& "$bt\aapt2.exe" compile --dir (Join-Path $proj 'res') -o (Join-Path $build 'res.zip')
if ($LASTEXITCODE -ne 0) { throw 'aapt2 compile failed' }

Write-Output '--- aapt2 link'
& "$bt\aapt2.exe" link -o (Join-Path $build 'base.apk') -I $jar `
  --manifest (Join-Path $proj 'AndroidManifest.xml') `
  -A (Join-Path $proj 'assets') `
  --min-sdk-version 24 --target-sdk-version 34 `
  (Join-Path $build 'res.zip')
if ($LASTEXITCODE -ne 0) { throw 'aapt2 link failed' }

Write-Output '--- javac'
New-Item -ItemType Directory -Force -Path (Join-Path $build 'classes') | Out-Null
& "$jdk\bin\javac.exe" -encoding UTF-8 -source 8 -target 8 -bootclasspath $jar `
  -classpath $jar -d (Join-Path $build 'classes') `
  (Join-Path $proj 'src\com\cuiwen\zombievillage\MainActivity.java')
if ($LASTEXITCODE -ne 0) { throw 'javac failed' }

Write-Output '--- d8'
New-Item -ItemType Directory -Force -Path (Join-Path $build 'dex') | Out-Null
& "$bt\d8.bat" --release --lib $jar --min-api 24 --output (Join-Path $build 'dex') `
  (Join-Path $build 'classes\com\cuiwen\zombievillage\MainActivity.class')
if ($LASTEXITCODE -ne 0) { throw 'd8 failed' }

Write-Output '--- pack dex into apk'
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$src = Join-Path $build 'base.apk'
$dst = Join-Path $build 'packed.apk'
Copy-Item -Force $src $dst
$zip = [System.IO.Compression.ZipFile]::Open($dst, 'Update')
$dex = Join-Path $build 'dex\classes.dex'
$entry = $zip.CreateEntry('classes.dex', [System.IO.Compression.CompressionLevel]::Optimal)
$es = $entry.Open()
$fs = [System.IO.File]::OpenRead($dex)
$fs.CopyTo($es)
$fs.Dispose(); $es.Dispose(); $zip.Dispose()

Write-Output '--- zipalign'
& "$bt\zipalign.exe" -p -f 4 $dst (Join-Path $build 'aligned.apk')
if ($LASTEXITCODE -ne 0) { throw 'zipalign failed' }

Write-Output '--- keystore'
$ks = Join-Path $proj 'release.keystore'
if (-not (Test-Path $ks)) {
  & "$jdk\bin\keytool.exe" -genkeypair -v -keystore $ks -alias zombie -keyalg RSA -keysize 2048 `
    -validity 10000 -storepass android -keypass android `
    -dname "CN=Huangcun Shichao, O=Cuiwen Studio, C=CN" | Out-Null
  if ($LASTEXITCODE -ne 0) { throw 'keytool failed' }
}

Write-Output '--- apksigner'
Remove-Item -Force $outApk -ErrorAction SilentlyContinue
& "$bt\apksigner.bat" sign --ks $ks --ks-key-alias zombie --ks-pass pass:android --key-pass pass:android `
  --out $outApk (Join-Path $build 'aligned.apk')
if ($LASTEXITCODE -ne 0) { throw 'apksigner failed' }

& "$bt\apksigner.bat" verify --print-certs $outApk
Get-Item $outApk | Select-Object FullName, Length
