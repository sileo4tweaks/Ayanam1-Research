param(
    [Parameter(Mandatory)]
    [string]$InputRoot
)
$ErrorActionPreference = 'Stop'
$manifest = @(foreach ($source in (Import-Csv (Join-Path $PSScriptRoot 'sources.csv'))) {
    $device = ($source.devices -split ';')[0]
    $buildFolder = Join-Path $InputRoot $source.build
    $files = @(Get-ChildItem -LiteralPath $buildFolder -Recurse -File -Filter 'sptm*.im4p' |
        Where-Object {
            $group = $_.Directory.Parent.Name -split '__', 2
            $product, $variant = $group[1] -split ',', 2
            $deviceProduct, $deviceVariant = $device -split ',', 2
            $product -eq $deviceProduct -and $deviceVariant -in ($variant -split '_')
        })
    if ($files.Count -ne 1 -or $files[0].Length -eq 0) {
        throw "Expected one nonempty SPTM file for $($source.build) $($source.devices)"
    }
    $file = $files[0]
    [pscustomobject]@{
        build = $source.build
        version = $source.version
        devices = $source.devices
        archive_group = $file.Directory.Parent.Name
        file = $file.Name
        bytes = $file.Length
        sha256 = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    }
})
$pairs = for ($i = 0; $i -lt $manifest.Count; $i++) {
    for ($j = $i + 1; $j -lt $manifest.Count; $j++) {
        $left = $manifest[$i]
        $right = $manifest[$j]
        [pscustomobject]@{
            left = $left.archive_group
            right = $right.archive_group
            left_bytes = $left.bytes
            right_bytes = $right.bytes
            delta_bytes = $right.bytes - $left.bytes
            same_size = $left.bytes -eq $right.bytes
            same_sha256 = $left.sha256 -eq $right.sha256
        }
    }
}
$manifest | Export-Csv (Join-Path $PSScriptRoot 'manifest.csv') -NoTypeInformation
$pairs | Export-Csv (Join-Path $PSScriptRoot 'pairs.csv') -NoTypeInformation
