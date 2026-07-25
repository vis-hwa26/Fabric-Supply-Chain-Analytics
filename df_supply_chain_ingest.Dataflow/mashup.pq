[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "supply_chain_dataset1 csv_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared #"supply_chain_dataset1 csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "deed9a6f-8b4b-49c3-866e-306851ac8f71"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "166989c0-ef79-427c-9e38-f03c48462948"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "supply_chain_dataset1.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 3", [Delimiter = ",", Columns = 15, QuoteStyle = QuoteStyle.None]),
  #"Promoted headers" = Table.PromoteHeaders(#"Imported CSV", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"Date", type date}, {"SKU_ID", type text}, {"Warehouse_ID", type text}, {"Supplier_ID", type text}, {"Region", type text}, {"Units_Sold", Int64.Type}, {"Inventory_Level", Int64.Type}, {"Supplier_Lead_Time_Days", Int64.Type}, {"Reorder_Point", Int64.Type}, {"Order_Quantity", Int64.Type}, {"Unit_Cost", type number}, {"Unit_Price", type number}, {"Promotion_Flag", Int64.Type}, {"Stockout_Flag", Int64.Type}, {"Demand_Forecast", type number}}),
  #"Removed columns" = Table.RemoveColumns(#"Changed column type", {"Stockout_Flag"})
in
  #"Removed columns";
shared #"supply_chain_dataset1 csv_DataDestination" = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "Manufacturing"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "supply_chain_cleaned", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
