CREATE TABLE [dbo].[Dim_Sku_Warehouse] (

	[SKU_Warehouse_ID] bigint NULL, 
	[SKU_ID] varchar(8000) NULL, 
	[Warehouse_ID] varchar(8000) NULL, 
	[Reorder_Point] bigint NULL, 
	[Supplier_Lead_Time_Days] bigint NULL
);