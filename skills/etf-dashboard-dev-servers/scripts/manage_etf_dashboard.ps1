param(
    [ValidateSet("status", "start", "stop", "restart-backend", "restart-frontend", "restart-all")]
    [string]$Action = "status",
    [int]$FrontendPort = 5173,
    [int]$BackendPort = 8000,
    [switch]$OpenBrowser
)

$ErrorActionPreference = "Stop"

$DashboardRoot = "C:\Code\Libraries\dashboards\equity_dashboard"
$BackendRoot = Join-Path $DashboardRoot "backend"
$FrontendRoot = Join-Path $DashboardRoot "frontend"
$PythonExe = "C:\ProgramData\anaconda3\python.exe"
$BackendUrl = "http://127.0.0.1:$BackendPort"
$FrontendUrl = "http://127.0.0.1:$FrontendPort"

function Get-PortOwner {
    param([int]$Port)
    $connections = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
    if (-not $connections) { return @() }
    $connections | ForEach-Object {
        $process = Get-CimInstance Win32_Process -Filter "ProcessId=$($_.OwningProcess)" -ErrorAction SilentlyContinue
        [pscustomobject]@{
            Port = $Port
            ProcessId = $_.OwningProcess
            Name = $process.Name
            CommandLine = $process.CommandLine
        }
    }
}

function Test-Backend {
    try {
        Invoke-RestMethod -Uri "$BackendUrl/api/tickers/categories" -TimeoutSec 5 | Out-Null
        return $true
    } catch {
        return $false
    }
}

function Test-Frontend {
    try {
        Invoke-WebRequest -Uri $FrontendUrl -UseBasicParsing -TimeoutSec 5 | Out-Null
        return $true
    } catch {
        return $false
    }
}

function Get-DashboardProcesses {
    $backendOwners = @(Get-PortOwner -Port $BackendPort | Where-Object { $_.CommandLine -like "*uvicorn app.main:app*" })
    $backendIds = @($backendOwners | ForEach-Object { $_.ProcessId })
    Get-CimInstance Win32_Process |
        Where-Object {
            ($backendIds -contains $_.ProcessId) -or
            ($_.CommandLine -like "*vite*" -and $_.CommandLine -like "*$FrontendRoot*")
        } |
        Select-Object ProcessId,Name,CommandLine
}

function Stop-DashboardBackend {
    Get-PortOwner -Port $BackendPort |
        Where-Object { $_.CommandLine -like "*uvicorn app.main:app*" } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
}

function Stop-DashboardFrontend {
    Get-CimInstance Win32_Process |
        Where-Object { $_.CommandLine -like "*vite*" -and $_.CommandLine -like "*$FrontendRoot*" } |
        ForEach-Object { Stop-Process -Id $_.ProcessId -Force }
}

function Start-Backend {
    if (Test-Backend) {
        Write-Output "backend healthy: $BackendUrl"
        return
    }

    $owners = @(Get-PortOwner -Port $BackendPort)
    if ($owners.Count -gt 0) {
        $dashboardOwner = $owners | Where-Object { $_.CommandLine -like "*uvicorn app.main:app*" }
        if ($dashboardOwner) {
            Stop-DashboardBackend
            Start-Sleep -Seconds 2
        } else {
            Write-Output "backend port $BackendPort is occupied by a non-dashboard process:"
            $owners | Format-List | Out-String | Write-Output
            throw "Refusing to stop unrelated process on backend port $BackendPort."
        }
    }

    Start-Process -FilePath $PythonExe `
        -ArgumentList @("-m","uvicorn","app.main:app","--host","127.0.0.1","--port",$BackendPort) `
        -WorkingDirectory $BackendRoot `
        -WindowStyle Hidden

    for ($i = 0; $i -lt 30; $i++) {
        Start-Sleep -Seconds 1
        if (Test-Backend) {
            Write-Output "backend started: $BackendUrl"
            return
        }
    }
    throw "Backend did not become healthy at $BackendUrl."
}

function Start-Frontend {
    if (Test-Frontend) {
        Write-Output "frontend healthy: $FrontendUrl"
        return
    }

    $owners = @(Get-PortOwner -Port $FrontendPort)
    if ($owners.Count -gt 0) {
        $dashboardOwner = $owners | Where-Object { $_.CommandLine -like "*vite*" -and $_.CommandLine -like "*$FrontendRoot*" }
        if ($dashboardOwner) {
            Stop-DashboardFrontend
            Start-Sleep -Seconds 2
        } else {
            Write-Output "frontend port $FrontendPort is occupied by a non-dashboard process:"
            $owners | Format-List | Out-String | Write-Output
            throw "Choose another -FrontendPort, for example 5174."
        }
    }

    $arguments = @(
        "-NoExit",
        "-Command",
        "`$env:ETF_DASHBOARD_BACKEND_URL='$BackendUrl'; npm run dev -- --host 127.0.0.1 --port $FrontendPort"
    )
    Start-Process -FilePath "powershell.exe" `
        -ArgumentList $arguments `
        -WorkingDirectory $FrontendRoot `
        -WindowStyle Hidden

    for ($i = 0; $i -lt 30; $i++) {
        Start-Sleep -Seconds 1
        if (Test-Frontend) {
            Write-Output "frontend started: $FrontendUrl"
            return
        }
    }
    throw "Frontend did not become healthy at $FrontendUrl."
}

function Show-Status {
    [pscustomobject]@{
        BackendUrl = $BackendUrl
        BackendHealthy = Test-Backend
        FrontendUrl = $FrontendUrl
        FrontendHealthy = Test-Frontend
        BackendPortOwners = @(Get-PortOwner -Port $BackendPort)
        FrontendPortOwners = @(Get-PortOwner -Port $FrontendPort)
        DashboardProcesses = @(Get-DashboardProcesses)
    } | ConvertTo-Json -Depth 6
}

switch ($Action) {
    "status" { Show-Status }
    "start" {
        Start-Backend
        Start-Frontend
        if ($OpenBrowser) { Start-Process $FrontendUrl }
        Show-Status
    }
    "stop" {
        Stop-DashboardFrontend
        Stop-DashboardBackend
        Show-Status
    }
    "restart-backend" {
        Stop-DashboardBackend
        Start-Sleep -Seconds 2
        Start-Backend
        Show-Status
    }
    "restart-frontend" {
        Stop-DashboardFrontend
        Start-Sleep -Seconds 2
        Start-Frontend
        if ($OpenBrowser) { Start-Process $FrontendUrl }
        Show-Status
    }
    "restart-all" {
        Stop-DashboardFrontend
        Stop-DashboardBackend
        Start-Sleep -Seconds 2
        Start-Backend
        Start-Frontend
        if ($OpenBrowser) { Start-Process $FrontendUrl }
        Show-Status
    }
}
