from pyspark.sql import SparkSession
from pyspark.sql.functions import to_timestamp,col, regexp_extract
from pyspark.sql.types import StructType, StringType, IntegerType, TimestampType

# 初始化 SparkSession
spark = SparkSession.builder \
    .appName("KafkaToPostgres") \
    .master("local[*]") \
    .config("spark.jars", "file:///D:/Microsoft/spark-3.5.6-bin-hadoop3/jars/postgresql-42.7.7.jar")\
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# 定义 Kafka 中的数据 schema

# 从 Kafka 读取流数据
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "click-topic") \
    .option("startingOffsets", "latest") \
    .load()

text_df = df.selectExpr("CAST(value AS STRING) as message")

# 正则提取字段
pattern = r"UserID=(\w+)\s+NewsID=(\w+)\s+ClickTime=([\d\-:\s]+)\s+DwellTime=(\d+)\s+Feedback=(\w+)"

parsed_df = text_df.select(
    regexp_extract("message", pattern, 1).alias("userid"),
    regexp_extract("message", pattern, 2).alias("newsid"),
    to_timestamp(regexp_extract("message", pattern, 3), "yyyy-MM-dd HH:mm:ss").alias("clicktime"),
    regexp_extract("message", pattern, 4).cast("int").alias("dwelltime"),
    regexp_extract("message", pattern, 5).alias("feedback")
)

# 写入 PostgreSQL
def write_to_postgres(batch_df, batch_id):
    
    batch_df.write \
        .format("jdbc") \
        .option("url", "jdbc:postgresql://localhost:5432/news_analysis") \
        .option("dbtable", "news_click_log") \
        .option("user", "postgres") \
        .option("password", "1234") \
        .option("driver", "org.postgresql.Driver") \
        .mode("append") \
        .save()

query = parsed_df.writeStream \
    .foreachBatch(write_to_postgres) \
    .outputMode("append") \
    .start()

query.awaitTermination()
