# Grafana Admin Secret

Create this Kubernetes Secret immediately before deploying Grafana.

Run in PowerShell:

$secure = Read-Host "Enter a strong Grafana admin password" -AsSecureString
$plain = [System.Net.NetworkCredential]::new("", $secure).Password
$tempFile = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + ".txt")

try {
    [System.IO.File]::WriteAllText(
        $tempFile,
        $plain,
        [System.Text.UTF8Encoding]::new($false)
    )

    kubectl create secret generic grafana-admin `
      --from-file="password=$tempFile" `
      -n monitoring
}
finally {
    Remove-Item -LiteralPath $tempFile -Force -ErrorAction SilentlyContinue
    Remove-Variable plain, secure, tempFile -ErrorAction SilentlyContinue
}

Do not commit the password, temporary file, or a generated Secret manifest to Git.
