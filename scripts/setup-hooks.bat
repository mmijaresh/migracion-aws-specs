@echo off
setlocal

for /f "delims=" %%i in ('git rev-parse --show-toplevel 2^>nul') do set REPO_ROOT=%%i
if not defined REPO_ROOT (
  echo [ERROR] No se detecto un repositorio git.
  exit /b 1
)

cd /d "%REPO_ROOT%"
git config core.hooksPath .githooks
if errorlevel 1 (
  echo [ERROR] No se pudo configurar core.hooksPath
  exit /b 1
)

echo [OK] Hooks configurados para este clon.
echo      core.hooksPath=.githooks
echo      Hook activo: .githooks/pre-commit
exit /b 0

