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
display(df.limit(5))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pdf = df.toPandas()
pdf.head()

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from sklearn.preprocessing import LabelEncoder

# Encode categorical columns into numbers (models need numeric input)
le_sku = LabelEncoder()
le_wh = LabelEncoder()
le_sup = LabelEncoder()
le_region = LabelEncoder()

pdf['SKU_ID_enc'] = le_sku.fit_transform(pdf['SKU_ID'])
pdf['Warehouse_ID_enc'] = le_wh.fit_transform(pdf['Warehouse_ID'])
pdf['Supplier_ID_enc'] = le_sup.fit_transform(pdf['Supplier_ID'])
pdf['Region_enc'] = le_region.fit_transform(pdf['Region'])

# Target: convert Stock_Status to 0/1
pdf['Target'] = pdf['Stock_Status'].apply(lambda x: 1 if x == "Below Reorder Point" else 0)

features = ['SKU_ID_enc', 'Warehouse_ID_enc', 'Supplier_ID_enc', 'Region_enc', 
            'Units_Sold', 'Supplier_Lead_Time_Days', 'Reorder_Point', 
            'Unit_Cost', 'Unit_Price', 'Promotion_Flag']

X = pdf[features]
y = pdf['Target']

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

pdf['Stock_Status'].value_counts()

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
