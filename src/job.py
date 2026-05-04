import argparse
from src.config import load_config
from src.spark_utils import build_spark
from src.schema import TITANIC_SCHEMA
from src.extract import download_file, extract_csv
from src.transform import transform_titanic, build_gold_summary
from src.quality import run_quality_checks, assert_quality
from src.load import load_parquet
from src.logger import get_logger

logger = get_logger("titanic_etl")

def main(config_path: str) -> None:
    config = load_config(config_path)
    spark = build_spark(config.app_name, config.shuffle_partitions)

    logger.info("Downloading raw source...")
    download_file(config.source_url, config.raw_path)

    logger.info("Reading raw dataset...")
    df_raw = extract_csv(spark, config.raw_path, TITANIC_SCHEMA)

    logger.info("Transforming silver dataset...")
    df_silver = transform_titanic(df_raw)

    logger.info("Running quality checks...")
    quality_results = run_quality_checks(df_raw, df_silver)
    logger.info(f"Quality results: {quality_results}")
    assert_quality(quality_results)

    logger.info("Building gold dataset...")
    df_gold = build_gold_summary(df_silver)

    logger.info("Writing silver output...")
    load_parquet(df_silver, config.silver_path, config.write_mode)

    logger.info("Writing gold output...")
    load_parquet(df_gold, config.gold_path, config.write_mode)

    logger.info("ETL pipeline completed successfully.")
    spark.stop()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to YAML config")
    args = parser.parse_args()
    main(args.config)
