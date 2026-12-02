# 🧪 Reporte Real de Pruebas de Estrés — SQL Server (`ERP_CRM_CONSUMO_RD_PRO`)

- **Fecha de ejecución:** 2026-12-02 03:46:53
- **Servidor:** `(localdb)\MSSQLLocalDB` | **Base de Datos:** `ERP_CRM_CONSUMO_RD_PRO`
- **Driver ODBC:** `ODBC Driver 18 for SQL Server`
- **Tablas auditadas:** 21 | **Filas totales:** 95,140
- **RCSI (Read Committed Snapshot):** INACTIVO (recomendado activar para 0 bloqueos lector-escritor)
- **Integridad de Datos (Pre vs Post Benchmark):** ✅ INTACTA (0 filas alteradas)
- **Veredicto Final QA:** **APROBADO (ENTERPRISE READY)**

## 📊 Resultados por Fase de Concurrencia

| Fase | Hilos | Ops OK | TPS Reales | Avg (ms) | P50 (ms) | P95 (ms) | P99 (ms) | Deadlocks | Errores |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Fase 1 — Baseline (1x) | 10 | 120 | **1323.0** | 4.45 | 2.58 | **16.62** | 31.55 | 0 | 0 |
| Fase 2 — Ramp-Up Carga (3x) | 25 | 300 | **1273.3** | 11.83 | 8.35 | **37.3** | 41.86 | 0 | 0 |
| Fase 3 — Pico Quincena (6x) | 50 | 600 | **1533.2** | 19.03 | 13.25 | **61.6** | 87.68 | 0 | 0 |
| Fase 4 — Estrés Extremo (10x) | 80 | 960 | **1562.7** | 30.99 | 14.42 | **159.29** | 204.75 | 0 | 0 |

## 🏆 Resumen Ejecutivo
- **Pico máximo sostenido:** `1562.7 ops/s`
- **Peor latencia P95 bajo estrés extremo (80 hilos):** `159.29 ms`
- **Deadlocks registrados:** `0`
- **Errores totales:** `0`

> Nota: Las pruebas de contención de escritura se ejecutaron con `ROLLBACK` automático para garantizar **0 alteraciones** sobre los registros de producción y mantener el cuadre financiero `Diff 0.00`.