"""Silver to Gold: SCD2 dimension + encounter fact via Delta MERGE."""
from delta.tables import DeltaTable
from pyspark.sql import functions as F

def merge_scd2(spark, source, target_path, key):
    target = DeltaTable.forPath(spark, target_path)
    (target.alias("t").merge(source.alias("s"), f"t.{key}=s.{key} AND t.is_current=true")
        .whenMatchedUpdate(condition="t.hash <> s.hash",
            set={"is_current": F.lit(False), "valid_to": F.current_date()})
        .whenNotMatchedInsertAll().execute())
