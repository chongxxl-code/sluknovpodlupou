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
# Use the same signed-in Windows profile even when the working directory changes.
$previousToken = $env:CLOUDFLARE_API_TOKEN
$profile = Join-Path $env:APPDATA 'xdg.config/.wrangler/config/default.toml'
if (!$previousToken -and (Test-Path $profile)) {
    $credential = [regex]::Match((Get-Content -Raw $profile), '(?m)^oauth_token\s*=\s*"([^"]+)"')
    if ($credential.Success) {$env:CLOUDFLARE_API_TOKEN = $credential.Groups[1].Value}
}
Push-Location $root
try {
    npx.cmd --yes wrangler@4.171.0 pages deploy $path --no-bundle --project-name sluknovpodlupou --branch staging --commit-hash $Commit
    if ($LASTEXITCODE) {throw 'Private preview restore failed'}
 } finally {
    Pop-Location
    $env:CLOUDFLARE_API_TOKEN = $previousToken
}
