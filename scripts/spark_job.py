from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as spark_sum
from pyspark.sql.functions import avg

spark = SparkSession.builder \
    .appName("Retail Sales ETL") \
    .getOrCreate()

df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .option("multiLine", "true") \
    .option("quote", '"') \
    .option("escape", '"') \
    .csv("data/clean_sales.csv")

print("\n========== Schema ==========")
df.printSchema()

print("\n========== Total Rows ==========")
print(df.count())

print("\n========== Sales by Category ==========")

sales_by_category = (
    df.groupBy("Category")
      .agg(spark_sum("Sales").alias("Total Sales"))
      .orderBy("Total Sales", ascending=False)
)

sales_by_category.show()

print("\n========== Average Profit by Region ==========")

profit_by_region = (
    df.groupBy("Region")
      .agg(avg("Profit").alias("Average Profit"))
)

profit_by_region.show()

spark.stop()