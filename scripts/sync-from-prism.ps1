param(
    [switch]$NoGit
)

$ErrorActionPreference = "Stop"

$instanceRoot = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot "..")).Path
$prismMc      = Join-Path $instanceRoot "minecraft"
$packRoot     = Join-Path $instanceRoot "pack"
$packwizExe   = Join-Path $instanceRoot ".tools\packwiz.exe"
$bootstrapJar = Join-Path $instanceRoot ".tools\packwiz-installer-bootstrap.jar"
$utf8NoBom    = [System.Text.UTF8Encoding]::new($false)

if (-not (Test-Path -LiteralPath $prismMc -PathType Container)) {
    throw "Prism instance minecraft folder not found: $prismMc"
}
if (-not (Test-Path -LiteralPath $packRoot -PathType Container)) {
    New-Item -ItemType Directory -Path $packRoot -Force | Out-Null
}
if (-not (Test-Path -LiteralPath $packwizExe -PathType Leaf)) {
    throw "packwiz.exe not found at: $packwizExe"
}
if (-not (Test-Path -LiteralPath $bootstrapJar -PathType Leaf)) {
    throw "packwiz-installer-bootstrap.jar not found at: $bootstrapJar"
}

function Write-Utf8NoBom {
    param([string]$Path, [string]$Content)
    $parent = Split-Path -Path $Path -Parent
    if ($parent -and -not (Test-Path -LiteralPath $parent)) {
        New-Item -ItemType Directory -Path $parent -Force | Out-Null
    }
    [System.IO.File]::WriteAllText($Path, $Content, $utf8NoBom)
}

function Reset-PackSubdir {
    param([string]$RelPath)
    $full = Join-Path $packRoot $RelPath
    if (Test-Path -LiteralPath $full) {
        Remove-Item -LiteralPath $full -Recurse -Force
    }
    New-Item -ItemType Directory -Path $full -Force | Out-Null
    return $full
}

function Get-PwFilename {
    param([string]$TomlContent)
    if ($TomlContent -match "(?m)^filename\s*=\s*'([^']+)'") {
        return $matches[1]
    }
    if ($TomlContent -match '(?m)^filename\s*=\s*"([^"]+)"') {
        return $matches[1]
    }
    return $null
}

function Sync-PwCategory {
    param(
        [string]$CategoryName,
        [string]$TargetSide,
        [string]$PayloadDir,
        [string[]]$IndexDirs,
        [string]$WarnExtension
    )

    $destDir = Reset-PackSubdir -RelPath $CategoryName
    $indexedFiles = [System.Collections.Generic.HashSet[string]]::new([System.StringComparer]::OrdinalIgnoreCase)
    $syncedCount = 0
    $skippedCount = 0

    $pwFiles = @()
    foreach ($idxDir in $IndexDirs) {
        if (Test-Path -LiteralPath $idxDir -PathType Container) {
            $pwFiles += Get-ChildItem -LiteralPath $idxDir -Filter "*.pw.toml" -File
        }
    }

    foreach ($pw in $pwFiles) {
        $raw = [System.IO.File]::ReadAllText($pw.FullName, [System.Text.Encoding]::UTF8)
        $filename = Get-PwFilename -TomlContent $raw
        if (-not $filename) {
            Write-Warning "[$CategoryName] Could not parse filename in $($pw.Name); skipping."
            continue
        }

        [void]$indexedFiles.Add($filename)
        $payloadPath = Join-Path $PayloadDir $filename
        if (-not (Test-Path -LiteralPath $payloadPath -PathType Leaf)) {
            Write-Host "[$CategoryName] Skipping $($pw.Name) (payload not present/enabled: $filename)" -ForegroundColor DarkGray
            $skippedCount++
            continue
        }

        $normalized = [regex]::Replace($raw, "(?m)^side\s*=\s*['""](?:server|)['""]", "side = '$TargetSide'")
        Write-Utf8NoBom -Path (Join-Path $destDir $pw.Name) -Content $normalized
        $syncedCount++
    }

    if (Test-Path -LiteralPath $PayloadDir -PathType Container) {
        $allPayloads = Get-ChildItem -LiteralPath $PayloadDir -Filter "*$WarnExtension" -File
        foreach ($item in $allPayloads) {
            if (-not $indexedFiles.Contains($item.Name)) {
                Write-Warning "[$CategoryName] Unindexed $WarnExtension file in Prism (not tracked): $($item.Name)"
            }
        }
    }

    return [pscustomobject]@{
        Synced  = $syncedCount
        Skipped = $skippedCount
    }
}

Write-Host "Syncing Prism instance into pack/: $instanceRoot" -ForegroundColor Cyan

# 1. Copy in-game icon
$mcIcon = Join-Path $prismMc "icon.png"
if (Test-Path -LiteralPath $mcIcon -PathType Leaf) {
    Copy-Item -LiteralPath $mcIcon -Destination (Join-Path $packRoot "icon.png") -Force
} else {
    Write-Warning "In-game icon.png not found at: $mcIcon"
}

# 2. Update [versions] in pack/pack.toml from mmc-pack.json
$mmcJsonPath  = Join-Path $instanceRoot "mmc-pack.json"
$packTomlPath = Join-Path $packRoot "pack.toml"
if ((Test-Path -LiteralPath $mmcJsonPath -PathType Leaf) -and (Test-Path -LiteralPath $packTomlPath -PathType Leaf)) {
    $mmc = [System.IO.File]::ReadAllText($mmcJsonPath, [System.Text.Encoding]::UTF8) | ConvertFrom-Json
    $mcVer = ($mmc.components | Where-Object { $_.uid -eq "net.minecraft" } | Select-Object -First 1).version
    $nfVer = ($mmc.components | Where-Object { $_.uid -eq "net.neoforged" } | Select-Object -First 1).version

    $packToml = [System.IO.File]::ReadAllText($packTomlPath, [System.Text.Encoding]::UTF8)
    if ($mcVer) {
        $packToml = [regex]::Replace($packToml, '(?m)^minecraft\s*=\s*"[^"]*"', "minecraft = `"$mcVer`"")
    }
    if ($nfVer) {
        $packToml = [regex]::Replace($packToml, '(?m)^neoforge\s*=\s*"[^"]*"', "neoforge = `"$nfVer`"")
    }
    Write-Utf8NoBom -Path $packTomlPath -Content $packToml
}

# 3. Sync .pw.toml manifests for mods, resourcepacks, and shaderpacks
$modsRes = Sync-PwCategory `
    -CategoryName "mods" `
    -TargetSide "both" `
    -PayloadDir (Join-Path $prismMc "mods") `
    -IndexDirs @((Join-Path $prismMc "mods\.index")) `
    -WarnExtension ".jar"

$rpRes = Sync-PwCategory `
    -CategoryName "resourcepacks" `
    -TargetSide "client" `
    -PayloadDir (Join-Path $prismMc "resourcepacks") `
    -IndexDirs @((Join-Path $prismMc "resourcepacks\.index")) `
    -WarnExtension ".zip"

$spRes = Sync-PwCategory `
    -CategoryName "shaderpacks" `
    -TargetSide "client" `
    -PayloadDir (Join-Path $prismMc "shaderpacks") `
    -IndexDirs @((Join-Path $prismMc "shaderpacks"), (Join-Path $prismMc "shaderpacks\.index")) `
    -WarnExtension ".zip"

# 4. Sync tracked configs and global datapacks from whitelist
[void](Reset-PackSubdir -RelPath "config")
[void](Reset-PackSubdir -RelPath "moonlight-global-datapacks")

$trackedListPath = Join-Path $instanceRoot "tracked-configs.txt"
$trackedItemsCount = 0
if (-not (Test-Path -LiteralPath $trackedListPath -PathType Leaf)) {
    throw "tracked-configs.txt not found at: $trackedListPath"
}

$trackedLines = [System.IO.File]::ReadAllLines($trackedListPath, [System.Text.Encoding]::UTF8)
foreach ($rawLine in $trackedLines) {
    $line = $rawLine.Trim()
    if (-not $line -or $line.StartsWith("#")) {
        continue
    }

    $relWin = $line.Replace('/', '\')
    $srcPath = Join-Path $prismMc $relWin
    $dstPath = Join-Path $packRoot $relWin

    if (-not (Test-Path -LiteralPath $srcPath)) {
        Write-Warning "[config] Tracked path missing in Prism minecraft folder: $line"
        continue
    }

    if (Test-Path -LiteralPath $srcPath -PathType Container) {
        if (Test-Path -LiteralPath $dstPath) {
            Remove-Item -LiteralPath $dstPath -Recurse -Force
        }
        $dstParent = Split-Path -Path $dstPath -Parent
        if ($dstParent -and -not (Test-Path -LiteralPath $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }
        Copy-Item -LiteralPath $srcPath -Destination $dstPath -Recurse -Force
    } else {
        $dstParent = Split-Path -Path $dstPath -Parent
        if ($dstParent -and -not (Test-Path -LiteralPath $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }
        Copy-Item -LiteralPath $srcPath -Destination $dstPath -Force
    }
    $trackedItemsCount++
}

# 5. Refresh Packwiz index.toml inside pack/
$indexTomlPath = Join-Path $packRoot "index.toml"
if (-not (Test-Path -LiteralPath $indexTomlPath -PathType Leaf)) {
    Write-Utf8NoBom -Path $indexTomlPath -Content "hash-format = `"sha256`"`n"
}

Push-Location -LiteralPath $packRoot
try {
    & $packwizExe refresh
    if ($LASTEXITCODE -ne 0) {
        throw "packwiz refresh failed with exit code $LASTEXITCODE"
    }
} finally {
    Pop-Location
}

# 6. Rebuild dist\Barry-Cooked-Prism-Import.zip
Add-Type -AssemblyName System.IO.Compression
Add-Type -AssemblyName System.IO.Compression.FileSystem
$distDir = Join-Path $instanceRoot "dist"
if (-not (Test-Path -LiteralPath $distDir -PathType Container)) {
    New-Item -ItemType Directory -Path $distDir -Force | Out-Null
}
$zipPath = Join-Path $distDir "Barry-Cooked-Prism-Import.zip"
if (Test-Path -LiteralPath $zipPath -PathType Leaf) {
    Remove-Item -LiteralPath $zipPath -Force
}

$instanceCfgContent = @'
[General]
ConfigVersion=1.3
InstanceType=OneSix
name=Barry Cooked
iconKey=barry_cooked
OverrideCommands=true
PreLaunchCommand="$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/BGW-10/barry-cooked-modpack/main/pack/pack.toml
'@ -replace "`r`n", "`n"

$zipArchive = [System.IO.Compression.ZipFile]::Open($zipPath, [System.IO.Compression.ZipArchiveMode]::Create)
try {
    $cfgEntry = $zipArchive.CreateEntry("instance.cfg")
    $cfgStream = $cfgEntry.Open()
    $cfgWriter = [System.IO.StreamWriter]::new($cfgStream, $utf8NoBom)
    try {
        $cfgWriter.Write($instanceCfgContent)
    } finally {
        $cfgWriter.Dispose()
    }

    [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zipArchive, (Join-Path $instanceRoot "mmc-pack.json"), "mmc-pack.json")
    [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zipArchive, (Join-Path $instanceRoot "barry_cooked.png"), "barry_cooked.png")
    [void][System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($zipArchive, $bootstrapJar, "minecraft/packwiz-installer-bootstrap.jar")
} finally {
    $zipArchive.Dispose()
}

Write-Host ""
Write-Host "=== Sync Complete ===" -ForegroundColor Green
Write-Host ("Mods: {0} synced ({1} skipped) | Resourcepacks: {2} ({3} skipped) | Shaderpacks: {4} ({5} skipped)" -f `
    $modsRes.Synced, $modsRes.Skipped, $rpRes.Synced, $rpRes.Skipped, $spRes.Synced, $spRes.Skipped)
Write-Host "Tracked config entries synced: $trackedItemsCount"
Write-Host "Prism import zip rebuilt: $zipPath"

if ($NoGit) {
    exit 0
}

# 7. Git status, commit, and push from instance root
Push-Location -LiteralPath $instanceRoot
try {
    if (-not (Test-Path -LiteralPath (Join-Path $instanceRoot ".git"))) {
        Write-Warning "Git repository is not initialized in $instanceRoot yet."
        exit 0
    }

    $gitStatus = git status --short
    if (-not $gitStatus) {
        Write-Host "`nNo changes to commit — Git repository is already up to date." -ForegroundColor Cyan
        exit 0
    }

    Write-Host "`nPending Git changes:" -ForegroundColor Yellow
    $gitStatus | ForEach-Object { Write-Host "  $_" }

    $defaultMsg = "Update modpack ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
    $msg = Read-Host "`nEnter commit message (press Enter for '$defaultMsg', or 'q' to cancel)"
    if ($msg -eq 'q') {
        Write-Host "Publish cancelled before committing." -ForegroundColor Yellow
        exit 0
    }
    if ([string]::IsNullOrWhiteSpace($msg)) {
        $msg = $defaultMsg
    }

    git add -A
    if ($LASTEXITCODE -ne 0) { throw "git add failed." }

    git commit -m $msg
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "git commit failed. Check your Git identity (user.name / user.email) and retry." -ForegroundColor Red
        exit 1
    }

    git push origin main
    if ($LASTEXITCODE -ne 0) {
        Write-Host ""
        Write-Host "git push failed. Check your GitHub remote access and run 'git push' manually." -ForegroundColor Red
        exit 1
    }

    Write-Host "`nPublished to GitHub successfully!" -ForegroundColor Green
} finally {
    Pop-Location
}
