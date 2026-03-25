from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

spark = SparkSession.builder \
    .appName("Lazy Evaluation Demo") \
    .master("local[1]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

data = [
    (1, "Alice", 20, "New York", 3000),
    (2, "Bob", 17, "Los Angeles", 1500),
    (3, "Charlie", 25, "New York", 4000),
    (4, "David", 30, "Los Angeles", 3500),
    (5, "Eve", 22, "Chicago", 3200)
]
columns = ["id", "name", "age", "city", "salary"]
df = spark.createDataFrame(data, columns)

print("1. DataFrame created from Python list")

filtered = df.filter(col("age") > 18)
print("2. Filter applied - no data processed yet")

grouped = filtered.groupBy("city").agg(sum("salary").alias("total_salary"))
print("3. GroupBy applied - no data processed yet")

with_bonus = grouped.withColumn("bonus", col("total_salary") * 1.1)
print("4. WithColumn applied - no data processed yet")

print("\n--- ACTION TRIGGERED (show forces execution) ---")
with_bonus.show()

spark.stop()