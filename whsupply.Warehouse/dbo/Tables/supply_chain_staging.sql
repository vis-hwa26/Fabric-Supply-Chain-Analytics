CREATE TABLE [dbo].[supply_chain_staging] (

	[Date] date NULL, 
	[SKU_ID] varchar(8000) NULL, 
	[Warehouse_ID] varchar(8000) NULL, 
	[Supplier_ID] varchar(8000) NULL, 
	[Region] varchar(8000) NULL, 
	[Units_Sold] bigint NULL, 
	[Inventory_Level] bigint NULL, 
	[Supplier_Lead_Time_Days] bigint NULL, 
	[Reorder_Point] bigint NULL, 
	[Order_Quantity] bigint NULL, 
	[Unit_Cost] float NULL, 
	[Unit_Price] float NULL, 
	[Promotion_Flag] bigint NULL, 
	[Demand_Forecast] float NULL, 
	[Stock_Status] varchar(8000) NULL, 
	[Year] int NULL, 
	[Month] int NULL, 
	[DayOfWeek] int NULL
);