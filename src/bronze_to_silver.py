"""Bronze to Silver: validate and standardise hospital encounters."""
from pyspark.sql import SparkSession, functions as F

def clean_encounters(df):
    return (df.dropDuplicates(["encounter_id"])
        .filter(F.col("encounter_id").isNotNull())
        .withColumn("admission_date", F.to_date("admission_ts"))
        .withColumn("department", F.initcap(F.trim("department")))
        .withColumn("_ingested_at", F.current_timestamp()))

if __name__ == "__main__":
    spark = SparkSession.builder.appName("hospital-bronze-silver").getOrCreate()
    bronze = spark.read.format("delta").load("/mnt/bronze/encounters")
    clean_encounters(bronze).write.format("delta").mode("overwrite").save("/mnt/silver/encounters")
