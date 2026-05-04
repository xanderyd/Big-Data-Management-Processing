from pyspark.sql import DataFrame
from pyspark.sql import functions as F

def transform_titanic(df: DataFrame) -> DataFrame:
    return (
        df
        .withColumn("Sex", F.coalesce(F.col("Sex"), F.lit("unknown")))
        .withColumn("Embarked", F.coalesce(F.col("Embarked"), F.lit("Unknown")))
        .withColumn("Cabin", F.coalesce(F.col("Cabin"), F.lit("Unknown")))
        .withColumn("Age", F.coalesce(F.col("Age"), F.lit(0.0)))
        .withColumn("Fare", F.coalesce(F.col("Fare"), F.lit(0.0)))
        .withColumn(
            "AgeGroup",
            F.when(F.col("Age") == 0, "Unknown")
             .when(F.col("Age") < 13, "Child")
             .when(F.col("Age") < 20, "Teen")
             .when(F.col("Age") < 60, "Adult")
             .otherwise("Senior")
        )
        .withColumn(
            "FareCategory",
            F.when(F.col("Fare") < 10, "Low")
             .when(F.col("Fare") < 50, "Medium")
             .otherwise("High")
        )
        .withColumn("FamilySize", F.col("SibSp") + F.col("Parch") + F.lit(1))
        .withColumn("IsAlone", F.when(F.col("FamilySize") == 1, 1).otherwise(0))
    )

def build_gold_summary(df: DataFrame) -> DataFrame:
    return (
        df.groupBy("Pclass", "Sex", "AgeGroup")
          .agg(
              F.count("*").alias("passenger_count"),
              F.round(F.avg("Survived"), 4).alias("survival_rate"),
              F.round(F.avg("Fare"), 2).alias("avg_fare"),
              F.round(F.avg("FamilySize"), 2).alias("avg_family_size")
          )
          .orderBy("Pclass", "Sex", "AgeGroup")
    )
