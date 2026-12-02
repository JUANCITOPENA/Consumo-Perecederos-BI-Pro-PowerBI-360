@echo off
chcp 65001 >nul
title Stress Test Real SQL Server — ERP_CRM_CONSUMO_RD_PRO
echo ========================================================================
echo   EJECUTANDO STRESS TEST CONCURRENTE REAL (SQL Server LocalDB)
echo ========================================================================
echo.
python "%~dp0stress_test_sqlserver.py"
echo.
pause
