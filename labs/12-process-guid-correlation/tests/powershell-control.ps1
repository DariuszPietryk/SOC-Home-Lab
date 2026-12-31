# Harmless reproduction aid. Use the same user/session/privilege for both variants.
# No live execution was performed as part of the repository publication checks.
[CmdletBinding()]
param([switch]$Encoded)

$Payload = "Write-Output 'SOC_PORTFOLIO_DE001'"
if ($Encoded) {
    $Argument = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($Payload))
    & powershell.exe -NoProfile -EncodedCommand $Argument
} else {
    & powershell.exe -NoProfile -Command $Payload
}
