from pyspark.sql import SparkSession

# Create a Spark session
spark = SparkSession.builder.appName("BigDataJob").getOrCreate()

# Load sample CSV data
df = spark.read.csv("data/sample.csv", header=True, inferSchema=True)

# Show first few rows
df.show()

# Stop session
spark.stop()
