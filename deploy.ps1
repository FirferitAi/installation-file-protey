param(
    [string]$Token = $env:GITHUB_TOKEN,
    [string]$Repo = "FirferitAi/installation-file-protey"
)

$ErrorActionPreference = "Stop"
if (-not $Token) {
    Write-Error "Нужен GitHub token: `$env:GITHUB_TOKEN = 'ghp_...' (scope: repo)."
    exit 1
}

$site = Split-Path -Parent $MyInvocation.MyCommand.Path
$auth = [Convert]::ToBase64String([Text.Encoding]::ASCII.GetBytes("x-access-token:$Token"))

Write-Host "1/3 push..."
git -C $site -c credential.helper= `
    -c "http.https://github.com/.extraheader=AUTHORIZATION: basic $auth" `
    push origin main

Write-Host "2/3 enable GitHub Pages..."
$headers = @{
    Authorization = "Bearer $Token"
    Accept        = "application/vnd.github+json"
    "User-Agent"  = "protey-deploy"
}
$body = '{"source":{"branch":"main","path":"/"}}'
try {
    Invoke-RestMethod -Method Post -Uri "https://api.github.com/repos/$Repo/pages" `
        -Headers $headers -Body $body -ContentType "application/json" | Out-Null
} catch {
    # already enabled -> update source instead
    Invoke-RestMethod -Method Put -Uri "https://api.github.com/repos/$Repo/pages" `
        -Headers $headers -Body $body -ContentType "application/json" | Out-Null
}

Write-Host "3/3 wait for the Pages build..."
$url = "https://firferitai.github.io/installation-file-protey/"
for ($i = 0; $i -lt 30; $i++) {
    Start-Sleep -Seconds 5
    try {
        $b = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repo/pages/builds/latest" -Headers $headers
        if ($b.status -eq "built") { break }
    } catch { }
}
Write-Host "Done: $url"
