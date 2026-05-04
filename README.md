# Titanic ETL Pipeline (Production Style)

Template ini menunjukkan struktur ETL yang lebih mirip project data engineering di perusahaan.

## Struktur
- `src/job.py` : entry point pipeline
- `src/extract.py` : extract layer
- `src/transform.py` : transform layer
- `src/quality.py` : data quality validation
- `src/load.py` : load layer
- `src/logger.py` : logger helper
- `config/config.yaml` : konfigurasi pipeline
- `requirements.txt` : dependency
- `tests/test_transform.py` : contoh unit test

## Cara jalan lokal
```bash
pip install -r requirements.txt
python -m src.job --config config/config.yaml
```

## Alur
1. Download raw source
2. Read CSV dengan explicit schema
3. Transform ke silver
4. Jalankan data quality checks
5. Build gold summary
6. Tulis Parquet output

