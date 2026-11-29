param(
  [Parameter(Mandatory=$true)][string]$Backup,
  [int]$Port=8765
)
$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$recovery=Join-Path $root 'recover_local.py'
if (-not (Test-Path -LiteralPath $recovery -PathType Leaf)) { throw 'Recovery absent : restaurer le lanceur et le script depuis une copie fiable.' }
# Use a validated, explicitly selected snapshot; current managed files differing from it are quarantined.
& python $recovery repair $root $Backup
if ($LASTEXITCODE -ne 0) { throw 'Restauration non validée ; lancement interrompu.' }
& python (Join-Path $root "engine_health.py") --start
if ($LASTEXITCODE -ne 0) { Write-Warning "Diagnostic IA indisponible; bibliothèque maintenue." }
Write-Host "Bibliothèque locale : http://127.0.0.1:$Port/survival.html"
& python -m http.server $Port --bind 127.0.0.1 --directory $root
