# Human-in-the-loop reproduction loop (PowerShell).
# Copy this file next to the code under test, edit the steps below, and run it
# in the user's terminal:  powershell -ExecutionPolicy Bypass -File .\hitl-loop.ps1
#
# Two helpers:
#   Step "<instruction>"            -> show instruction, wait for Enter
#   Capture NAME "<question>"       -> show question, record the answer as NAME
#
# At the end, captured values print as NAME=VALUE for the agent to parse.
# Captured values are echoed back, so capture observations only. Leave signing
# in, pairing secrets and passwords to the user as a Step.

$ErrorActionPreference = 'Stop'
$captured = [ordered]@{}

function Step([string]$Instruction) {
    Write-Host "`n>>> $Instruction"
    [void](Read-Host '    [Enter when done]')
}

function Capture([string]$Name, [string]$Question) {
    Write-Host "`n>>> $Question"
    $captured[$Name] = Read-Host '    >'
}

# --- edit below ---------------------------------------------------------

Step 'Start the server: python prototypes/relay/server.py, and wait for "Relay: connected".'

Step 'On the iPhone, turn Wi-Fi off so it is on mobile data.'

Capture UPLOAD_OK 'Back up one photo. Did the tile turn green? (y/n)'

Capture UPLOAD_SECONDS 'Roughly how many seconds did it take?'

# --- edit above ---------------------------------------------------------

Write-Host "`n--- Captured ---"
foreach ($k in $captured.Keys) { Write-Host "$k=$($captured[$k])" }
