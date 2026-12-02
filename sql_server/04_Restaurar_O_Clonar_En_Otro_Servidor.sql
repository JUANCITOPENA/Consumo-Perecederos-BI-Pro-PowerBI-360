-- ============================================================================
-- SCRIPT 04: RESTAURAR COPIA EXACTA (.BAK) EN OTRO SERVIDOR / PC (EJ. 192.168.2.22)
-- ============================================================================
-- Si 10.0.0.15 y 192.168.2.22 son distintas IPs de TU MISMA PC (casa vs oficina):
--   NO necesitas restaurar nada: ambas apuntan a tu instancia MSSQLSERVER (puerto 1433)
--   donde ERP_CRM_CONSUMO_RD_PRO ya está desplegada y escuchando en todas las IPs.
--   Solo conéctate a: 10.0.0.15   o   192.168.2.22   o   localhost   o   JUANCITONEO
--   Usuario SQL: JUANCITO (rol db_owner) o Autenticación de Windows.
--
-- Si 192.168.2.22 es OTRA PC física distinta en tu red de oficina:
--   OPCIÓN A (Un solo comando desde Python en esta PC cuando estés en esa red):
--     python scripts\cargar_sqlserver.py 192.168.2.22
--
--   OPCIÓN B (Restaurar el archivo .bak directamente en SSMS de la otra PC):
--     1. Copia .backup\ERP_CRM_CONSUMO_RD_PRO.bak a la carpeta de backups de la otra PC.
--     2. Ejecuta este bloque ajustando la ruta del .bak y la carpeta DATA del destino:
-- ============================================================================

/*
USE [master];
GO

-- Paso 1: Ver nombres lógicos internos del backup
RESTORE FILELISTONLY
FROM DISK = N'C:\Backup\ERP_CRM_CONSUMO_RD_PRO.bak';
GO

-- Paso 2: Restaurar la base completa (21 tablas, 49 FKs, 6 vistas, 95,139 filas)
RESTORE DATABASE [ERP_CRM_CONSUMO_RD_PRO]
FROM DISK = N'C:\Backup\ERP_CRM_CONSUMO_RD_PRO.bak'
WITH
    MOVE N'ERP_CRM_CONSUMO_RD_PRO'     TO N'C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA\ERP_CRM_CONSUMO_RD_PRO.mdf',
    MOVE N'ERP_CRM_CONSUMO_RD_PRO_log' TO N'C:\Program Files\Microsoft SQL Server\MSSQL16.MSSQLSERVER\MSSQL\DATA\ERP_CRM_CONSUMO_RD_PRO_log.ldf',
    REPLACE,
    RECOVERY,
    STATS = 20;
GO

-- Paso 3: Asignar permiso db_owner al usuario JUANCITO si existe en el servidor destino
USE [ERP_CRM_CONSUMO_RD_PRO];
GO
IF EXISTS (SELECT 1 FROM sys.server_principals WHERE name = N'JUANCITO')
BEGIN
    IF NOT EXISTS (SELECT 1 FROM sys.database_principals WHERE name = N'JUANCITO')
        CREATE USER [JUANCITO] FOR LOGIN [JUANCITO];
    ALTER ROLE [db_owner] ADD MEMBER [JUANCITO];
END;
GO
*/
