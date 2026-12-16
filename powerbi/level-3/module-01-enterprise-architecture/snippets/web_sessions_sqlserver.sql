-- Lab 1 Part A, Path 1: load web_sessions.csv into SQL Server so Power BI can
-- use it in DirectQuery mode. Works on SQL Server Express / LocalDB / Developer
-- edition (all free) and on Azure SQL Database (replace BULK INSERT with the
-- Azure Data Studio import wizard or BULK INSERT from Blob storage).
-- Run in SSMS or Azure Data Studio. Edit the path on the BULK INSERT line.

IF DB_ID('Meridian') IS NULL CREATE DATABASE Meridian;
GO
USE Meridian;
GO

-- 1. Staging table: everything as text so the load never fails on a type.
DROP TABLE IF EXISTS dbo.WebSessions_Staging;
CREATE TABLE dbo.WebSessions_Staging (
    SessionID         VARCHAR(20),
    SessionStart      VARCHAR(30),
    CustomerID        VARCHAR(20),
    Device            VARCHAR(20),
    Channel           VARCHAR(30),
    LandingCategory   VARCHAR(30),
    PagesViewed       VARCHAR(10),
    DurationSeconds   VARCHAR(10),
    AddedToCart       VARCHAR(10),
    Converted         VARCHAR(10),
    RevenueAttributed VARCHAR(20)
);

BULK INSERT dbo.WebSessions_Staging
FROM 'C:\bi-courses\shared-data\data\L3-enterprise\web_sessions.csv'   -- <-- your path
WITH (FORMAT = 'CSV', FIRSTROW = 2, FIELDTERMINATOR = ',', ROWTERMINATOR = '0x0a', TABLOCK);

-- 2. Typed table. Converted/AddedToCart are TINYINT (0/1), not BIT, because
--    SUM() is not allowed on BIT and DirectQuery pushes SUM to the source.
--    SessionDate and SessionHour are persisted computed columns so Power BI
--    needs no transformation step (nothing to fold) to relate to Dates.
DROP TABLE IF EXISTS dbo.WebSessions;
CREATE TABLE dbo.WebSessions (
    SessionID         VARCHAR(20)   NOT NULL PRIMARY KEY,
    SessionStart      DATETIME2(0)  NOT NULL,
    CustomerID        VARCHAR(20)   NULL,
    Device            VARCHAR(20)   NOT NULL,
    Channel           VARCHAR(30)   NOT NULL,
    LandingCategory   VARCHAR(30)   NOT NULL,
    PagesViewed       INT           NOT NULL,
    DurationSeconds   INT           NOT NULL,
    AddedToCart       TINYINT       NOT NULL,
    Converted         TINYINT       NOT NULL,
    RevenueAttributed DECIMAL(12,2) NOT NULL,
    SessionDate AS CAST(SessionStart AS DATE) PERSISTED,
    SessionHour AS DATEPART(HOUR, SessionStart) PERSISTED
);

INSERT INTO dbo.WebSessions
    (SessionID, SessionStart, CustomerID, Device, Channel, LandingCategory,
     PagesViewed, DurationSeconds, AddedToCart, Converted, RevenueAttributed)
SELECT
    SessionID,
    CAST(SessionStart AS DATETIME2(0)),
    NULLIF(CustomerID, ''),
    Device, Channel, LandingCategory,
    CAST(PagesViewed AS INT),
    CAST(DurationSeconds AS INT),
    CASE WHEN AddedToCart IN ('True', 'TRUE', '1') THEN 1 ELSE 0 END,
    CASE WHEN Converted   IN ('True', 'TRUE', '1') THEN 1 ELSE 0 END,
    CAST(RevenueAttributed AS DECIMAL(12,2))
FROM dbo.WebSessions_Staging;

DROP TABLE dbo.WebSessions_Staging;

-- 3. Indexes that the DirectQuery queries in the lab will use.
CREATE INDEX IX_WebSessions_SessionDate ON dbo.WebSessions (SessionDate) INCLUDE (Device, Channel, Converted, RevenueAttributed);
CREATE INDEX IX_WebSessions_Device ON dbo.WebSessions (Device);

-- 4. Verify. Expected: 300000 rows, 19146 conversions, 4042829.24 revenue,
--    669 distinct days. By device: Desktop 105078, Mobile 174078, Tablet 20844.
SELECT COUNT(*) AS Sessions, SUM(Converted) AS Conversions,
       SUM(RevenueAttributed) AS Revenue, COUNT(DISTINCT SessionDate) AS Days
FROM dbo.WebSessions;
SELECT Device, COUNT(*) AS Sessions FROM dbo.WebSessions GROUP BY Device ORDER BY Device;

-- 5. Optional (stretch 3): a Dates table from the same database, so the
--    Meridian Dates table can be sourced here and set to Dual.
-- DROP TABLE IF EXISTS dbo.Dates;
-- CREATE TABLE dbo.Dates ([Date] DATE PRIMARY KEY, DateKey INT, [Year] INT, [Quarter] VARCHAR(2),
--     YearQuarter VARCHAR(7), MonthNumber INT, MonthName VARCHAR(10), MonthShort VARCHAR(3),
--     YearMonth VARCHAR(7), DayOfWeek INT, DayName VARCHAR(10), IsWeekend VARCHAR(5),
--     FiscalYear INT, FiscalQuarter VARCHAR(3));
-- BULK INSERT dbo.Dates FROM 'C:\bi-courses\shared-data\data\L1-core\dates.csv'
-- WITH (FORMAT = 'CSV', FIRSTROW = 2, ROWTERMINATOR = '0x0a');
