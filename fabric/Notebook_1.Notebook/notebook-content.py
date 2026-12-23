# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************
#
# Welcome to your new notebook
# Type here in the cell editor to add code!
from pyspark.sql import Row
df = spark.createDataFrame([Row(id=1, item="Bike"), Row(id=2, item="Helmet")])
print(df.count())

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
