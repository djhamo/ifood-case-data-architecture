
# Validação local da qualidade do código.

$ErrorActionPreference = "Stop"

function Invoke-Validation {
    param(
        [string]$Description,
        [string[]]$Arguments
    )

    Write-Host "`n$Description" -ForegroundColor Cyan

    & python @Arguments

    if ($LASTEXITCODE -ne 0) {
        throw "Falha na etapa: $Description"
    }

    Write-Host "APROVADO" -ForegroundColor Green
}

Invoke-Validation "Organização e correção dos imports" `
    @("-m", "ruff", "check", "src", "tests", "--fix")

Invoke-Validation "Formatação do código" `
    @("-m", "ruff", "format", "src", "tests")

Invoke-Validation "Validação de qualidade" `
    @("-m", "ruff", "check", "src", "tests")

Invoke-Validation "Validação da formatação" `
    @("-m", "ruff", "format", "--check", "src", "tests")

Invoke-Validation "Testes unitários" `
    @("-m", "pytest", "tests/unit", "-v")

Invoke-Validation "Consistência das dependências" `
    @("-m", "pip", "check")

Write-Host "`nTodas as validações foram aprovadas." `
    -ForegroundColor Green
