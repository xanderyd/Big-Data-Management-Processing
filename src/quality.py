from pyspark.sql import DataFrame
from pyspark.sql import functions as F

def run_quality_checks(df_before: DataFrame, df_after: DataFrame) -> dict:
    results = {
        "null_passenger_id": df_after.filter(F.col("PassengerId").isNull()).count(),
        "invalid_survived": df_after.filter(~F.col("Survived").isin([0, 1])).count(),
        "invalid_pclass": df_after.filter(~F.col("Pclass").isin([1, 2, 3])).count(),
        "row_count_before": df_before.count(),
        "row_count_after": df_after.count(),
    }
    return results

def assert_quality(results: dict) -> None:
    assert results["null_passenger_id"] == 0, "PassengerId contains nulls"
    assert results["invalid_survived"] == 0, "Survived contains invalid values"
    assert results["invalid_pclass"] == 0, "Pclass contains invalid values"
    assert results["row_count_before"] == results["row_count_after"], "Row count changed unexpectedly"
