# Build dist/meet-popout-window-<version>.zip from src/ for store upload.
# The same zip is uploaded to the Chrome Web Store and Edge Add-ons.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$src = Join-Path $root 'src'
$version = (Get-Content (Join-Path $src 'manifest.json') -Raw | ConvertFrom-Json).version
$dist = Join-Path $root 'dist'
New-Item -ItemType Directory -Force $dist | Out-Null
$zip = Join-Path $dist "meet-popout-window-$version.zip"
if (Test-Path $zip) { Remove-Item $zip }
# manifest.json must sit at the zip root, so zip the contents of src/.
Compress-Archive -Path (Join-Path $src '*') -DestinationPath $zip
Write-Output $zip
