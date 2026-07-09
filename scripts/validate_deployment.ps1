param(
    [Parameter(Mandatory = $true)]
    [string]$BaseUrl
)

$ErrorActionPreference = "Stop"

Write-Host "Validando despliegue en $BaseUrl"

Write-Host "Probando /health"
Invoke-RestMethod -Uri "$BaseUrl/health"

Write-Host "Probando /knowledge"
Invoke-RestMethod -Uri "$BaseUrl/knowledge"

Write-Host "Probando /ask"
$body = @{
    question = "Explica que es RAG y que papel cumple Azure SQL en esta practica"
} | ConvertTo-Json

Invoke-RestMethod `
    -Method Post `
    -Uri "$BaseUrl/ask" `
    -ContentType "application/json" `
    -Body $body

Write-Host "Validacion completada correctamente."