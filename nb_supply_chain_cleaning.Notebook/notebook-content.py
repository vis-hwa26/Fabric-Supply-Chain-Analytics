# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "166989c0-ef79-427c-9e38-f03c48462948",
# META       "default_lakehouse_name": "Manufacturing",
# META       "default_lakehouse_workspace_id": "deed9a6f-8b4b-49c3-866e-306851ac8f71",
# META       "known_lakehouses": [
# META         {
# META           "id": "166989c0-ef79-427c-9e38-f03c48462948"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

df = spark.sql("SELECT * FROM Manufacturing.dbo.supply_chain_cleaned")
display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.printSchema()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("Row Count: ",df.count())
display(df.describe())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# result = df.groupBy("Order_Quantity").count().orderBy("Order_Quantity")
# result.show(result.count(), truncate=False)

df.select("Order_Quantity").distinct().count()


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df.groupBy("Order_Quantity") \
.count() \
.orderBy("Order_Quantity") \
.show(310)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col, sum

display(df.select([sum(col(c).isNull().cast("int")).alias(c) for c in df.columns]))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("Total Rows",df.count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

print("Distinct Rows",df.distinct().count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(df.select("SKU_ID").distinct().count())
display(df.select("Warehouse_ID").distinct().count())
display(df.select("Supplier_ID").distinct().count())
display(df.select("Region").distinct().count())
display(df.select("Reorder_Point").distinct().count())
display(df.select("Supplier_Lead_Time_Days").distinct().count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from pyspark.sql.functions import col,when,year,month,dayofweek

df_clean = df.withColumn(
    "Stock_Status",
    when(col("Inventory_Level")<=col("Reorder_Point"),"Below Reorder Point").otherwise("Healthy")
).withColumn("Year",year(col("Date"))
).withColumn("Month",month(col("Date"))
).withColumn("DayOfWeek",dayofweek(col("Date")))

display(df_clean.limit(5))



# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

df_clean.write.format("delta").mode("overwrite").option("overwriteSchema","True").saveAsTable("Supply_Chain_Cleaned")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

display(spark.sql("SELECT * FROM Manufacturing.dbo.supply_chain_cleaned LIMIT 20"))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************


# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

