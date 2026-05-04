import os
import urllib.request
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.types import StructType

def download_file(url: str, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    urllib.request.urlretrieve(url, output_path)

def extract_csv(spark: SparkSession, path: str, schema: StructType) -> DataFrame:
    return (
        spark.read
        .option("header", True)
        .schema(schema)
        .csv(path)
    )
