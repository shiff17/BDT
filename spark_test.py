from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Fashion Analysis") \
    .getOrCreate()

# Load your CSV
df = spark.read.csv("style.csv", header=True, inferSchema=True)

# Show data
df.show(5)

# Trend by category
df.groupBy("articleType").count().orderBy("count", ascending=False).show()

# Trend by season
df.groupBy("season").count().show()
