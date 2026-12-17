---
name: etf-dashboard-dev-servers
description: Start, stop, restart, verify, and switch the ETF dashboard frontend/backend dev servers. Use when working in ETFPlatform or the equity_dashboard app and the user asks to run the UI, restart backend after code changes, switch frontend ports, diagnose localhost 8000/5173/5174 servers, or recover from stale FastAPI/Vite processes.
---

# ETF Dashboard Dev Servers

## Core Paths

- ETFPlatform repo: `C:\Code\Libraries\ETFPlatform`
- Dashboard root: `C:\Code\Libraries\dashboards\equity_dashboard`
- Backend root: `C:\Code\Libraries\dashboards\equity_dashboard\backend`
- Frontend root: `C:\Code\Libraries\dashboards\equity_dashboard\frontend`
- Backend URL: `http://127.0.0.1:8000`
- Default frontend URL: `http://127.0.0.1:5173`

## Preferred Workflow

Use the bundled helper first:

```powershell
& "C:\Users\tamaghna\.codex\skills\etf-dashboard-dev-servers\scripts\manage_etf_dashboard.ps1" status
& "C:\Users\tamaghna\.codex\skills\etf-dashboard-dev-servers\scripts\manage_etf_dashboard.ps1" start
```

Use the repo launcher for a user-visible normal start:

```powershell
& "C:\Code\Libraries\dashboards\equity_dashboard\run.ps1" -SkipNpmInstall
```

The launcher is best when the user wants to open/use the full app. The helper script is best when Codex needs to inspect, restart, or switch processes during debugging.

## Starting Servers

1. Check status first.
2. Start backend before frontend.
3. Verify backend with `GET /api/tickers/categories`.
4. Start frontend on 5173 unless that exact port is occupied.
5. If 5173 is occupied by an existing healthy Vite dashboard, reuse it. If it is occupied by another process, use 5174 and tell the user the alternate URL.

Manual backend command:

```powershell
Start-Process -FilePath "C:\ProgramData\anaconda3\python.exe" `
  -ArgumentList @("-m","uvicorn","app.main:app","--host","127.0.0.1","--port","8000") `
  -WorkingDirectory "C:\Code\Libraries\dashboards\equity_dashboard\backend" `
  -WindowStyle Hidden
```

Manual frontend command:

```powershell
$env:ETF_DASHBOARD_BACKEND_URL = "http://127.0.0.1:8000"
npm run dev -- --host 127.0.0.1 --port 5173
```

## Restarting And Switching

- Backend code/config changed: restart backend, then verify `http://127.0.0.1:8000/api/tickers/categories`.
- Frontend code changed: prefer Vite hot reload; restart frontend only if the dev server is stale, wedged, or on the wrong port.
- Frontend port switch: stop only the dashboard Vite process on the old port, then start the new port with `ETF_DASHBOARD_BACKEND_URL=http://127.0.0.1:8000`.
- Backend port 8000 occupied by an unrelated process: do not kill it. Ask or use a different backend port only if the frontend proxy/env is also updated.

## Process Safety

Before stopping a process, inspect command lines:

```powershell
Get-CimInstance Win32_Process |
  Where-Object { $_.CommandLine -match "uvicorn app.main:app|vite" } |
  Select-Object ProcessId,Name,CommandLine
```

Only stop processes whose command line clearly belongs to:

- dashboard backend: port 8000 owner with command line containing `uvicorn app.main:app`
- dashboard frontend: Vite from `...\equity_dashboard\frontend`

Do not terminate unrelated Python, Jupyter, Node, Codex, or user processes.

## Verification

After every start/restart, report:

- backend health status and URL
- frontend URL
- whether any ports were reused or switched
- any stale process that was intentionally restarted

For UI-sensitive work, use Playwright/browser verification after the servers are healthy.
