import os
import argparse

# --- TAMBAHKAN BARIS INI ---
# Memaksa Python mengenali lokasi Hadoop/Winutils di Windows
os.environ["HADOOP_HOME"] = r"C:\hadoop"
# ---------------------------

from src.job import main as run_etl_job

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Jalankan Titanic ETL Pipeline")
    parser.add_argument(
        "--config", 
        type=str, 
        default="config/config.yaml", 
        help="Path ke file konfigurasi YAML"
    )
    args = parser.parse_args()

    if not os.path.exists(args.config):
        print(f"Error: File konfigurasi tidak ditemukan di '{args.config}'")
        print("Pastikan Anda menjalankan script dari root directory project.")
        exit(1)
        
    print(f"🚀 Memulai ETL pipeline menggunakan konfigurasi: {args.config}")
    run_etl_job(args.config)