param([Parameter(Mandatory=$true)][ValidatePattern('^[0-9a-f]{40}$')][string]$Commit)
$ErrorActionPreference = 'Stop'
$root = Join-Path $env:LOCALAPPDATA "SluknovAtlas/releases/$Commit"
$path = Join-Path $root 'encrypted'
$manifest = Get-Content -Raw (Join-Path $root 'sha256.json') | ConvertFrom-Json
$files = @(Get-ChildItem -LiteralPath $path -File)
if ($files.Count -ne @($manifest).Count -or (Get-ChildItem $path -Directory)) {throw 'Unexpected bundle contents'}
foreach ($f in $files) {
    $expected = @($manifest | Where-Object name -eq $f.Name)
    if ($expected.Count -ne 1 -or (Get-FileHash $f.FullName).Hash -ne $expected[0].sha256) {throw 'Hash mismatch'}
}
if (!(Test-Path "$path/_worker.js") -or !(Test-Path "$path/_routes.json")) {throw 'Missing private preview gate'}
$env:CLOUDFLARE_ACCOUNT_ID = '1ab4beb6048a196c22bbe9f4efe1bf06'
$env:XDG_CONFIG_HOME = Join-Path $env:APPDATA 'xdg.config'
Push-Location $root
try {
    npx.cmd --yes wrangler@4.171.0 pages deploy $path --no-bundle --project-name sluknovpodlupou --branch staging --commit-hash $Commit
    if ($LASTEXITCODE) {throw 'Private preview restore failed'}
} finally {Pop-Location}
