# Build dist_win\Z2-ReConnect-Installer.exe (requires Python 3.9+). Bundle the patches, intro and bridge.
# The djay mapping is a separate package (make_release.py).
python -m pip install --quiet pyinstaller
$bridge = Join-Path $PSScriptRoot "z2rc_bridge.z2bridge"
$bridgeSha = "8FB01668890AEE2FAC89CB6FDE9CF8C7F47887E23A521E0B8DB6DB95FAB88C3B"   # = z2_installer.BRIDGE_SHA256
if (-not (Test-Path $bridge) -or (Get-FileHash $bridge -Algorithm SHA256).Hash -ne $bridgeSha) { throw "Bridge missing or checksum incorrect: $bridge" }
$data = @()
foreach ($f in (Get-ChildItem *.z2patch) + (Get-ChildItem *.z2p51) + (Get-Item intro.frames) + (Get-Item $bridge)) { $data += "--add-data"; $data += "$($f.FullName);." }
python -m PyInstaller --onefile --windowed --name Z2-ReConnect-Installer @data --distpath dist_win --workpath "$env:TEMP\z2build" --specpath "$env:TEMP\z2build" z2_installer.py
