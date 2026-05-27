# Wrapper that loads API keys from the user registry and runs api_runner.
#
# Usage:
#   .\scripts\run_model.ps1 gemini    [extra_args]
#   .\scripts\run_model.ps1 openai    [extra_args]
#   .\scripts\run_model.ps1 anthropic [extra_args]
#
# Examples:
#   # Tiny smoke test
#   .\scripts\run_model.ps1 gemini --max-requests 3
#
#   # Full run (resume-safe — re-run anytime if interrupted)
#   .\scripts\run_model.ps1 gemini --max-requests 1500
#   .\scripts\run_model.ps1 openai --max-requests 1500
#   .\scripts\run_model.ps1 anthropic --max-requests 1500

param(
    [Parameter(Mandatory=$true)]
    [ValidateSet("gemini","openai","anthropic")]
    [string]$Provider,

    [Parameter(ValueFromRemainingArguments=$true)]
    $Extra
)

# Reload env vars from the user-level registry so this works even in a shell
# that was already running when `setx` was executed.
$env:OPENAI_API_KEY    = [Environment]::GetEnvironmentVariable("OPENAI_API_KEY",    "User")
$env:ANTHROPIC_API_KEY = [Environment]::GetEnvironmentVariable("ANTHROPIC_API_KEY", "User")
$env:GEMINI_API_KEY    = [Environment]::GetEnvironmentVariable("GEMINI_API_KEY",    "User")

# Provider-specific defaults
switch ($Provider) {
    "gemini"    { $model = "gemini-2.5-flash";            $tag = "gemini" }
    "openai"    { $model = "gpt-4o";                      $tag = "gpt4o"  }
    "anthropic" { $model = "claude-sonnet-4-6";           $tag = "claude" }
}

# Sanity check that the right key is set before spending money
$keyVar = switch ($Provider) {
    "gemini"    { "GEMINI_API_KEY" }
    "openai"    { "OPENAI_API_KEY" }
    "anthropic" { "ANTHROPIC_API_KEY" }
}
$keyVal = (Get-Item "Env:$keyVar" -ErrorAction SilentlyContinue).Value
if (-not $keyVal) {
    Write-Host "ERROR: $keyVar is not set. Run:" -ForegroundColor Red
    Write-Host "  setx $keyVar `"your-key-here`"" -ForegroundColor Yellow
    Write-Host "Then open a new terminal and retry." -ForegroundColor Yellow
    exit 1
}
Write-Host "Using $Provider | model=$model | key=${keyVar}(len=$($keyVal.Length))" -ForegroundColor Cyan

# Locate project root (this script lives in scripts/)
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

# Build & run
$argList = @(
    "scripts/api_runner.py",
    "--input",   "data/processed/hq_experiment_input.jsonl",
    "--output",  "results/hq/raw_outputs_$tag.json",
    "--log",     "results/hq/$tag.log.jsonl",
    "--provider", $Provider,
    "--model",    $model,
    "--max-tokens", "1024"
)
# Gemini on paid tier (Vertex/GCP project): no pacing needed.
# (Previously: --call-delay 7 --retry-delay 15 for free tier)
if ($Extra) { $argList += $Extra }

Write-Host "Running: py -3 $($argList -join ' ')" -ForegroundColor DarkGray
& py -3 @argList
