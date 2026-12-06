$ErrorActionPreference = 'Stop'
$file = Join-Path $env:LOCALAPPDATA 'SluknovAtlas/preview-1.0-RC.dpapi'
$secret = Get-Content -Raw $file | ConvertTo-SecureString
Set-Clipboard -Value ([Net.NetworkCredential]::new('', $secret).Password)
Start-Process 'https://staging.sluknovpodlupou.pages.dev'
Write-Output 'Uživatel: atlas. Vložte heslo ze schránky. Po přihlášení vymažte schránku.'
