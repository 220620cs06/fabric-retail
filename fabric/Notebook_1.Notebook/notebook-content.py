
from pyspark.sql import Row
df = spark.createDataFrame([Row(id=1, item="Bike"), Row(id=2, item="Helmet")])
print(df.count())


