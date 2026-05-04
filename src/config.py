from dataclasses import dataclass
import yaml

@dataclass
class PipelineConfig:
    app_name: str
    source_url: str
    raw_path: str
    silver_path: str
    gold_path: str
    shuffle_partitions: int = 4
    write_mode: str = "overwrite"

def load_config(path: str) -> PipelineConfig:
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return PipelineConfig(**data)
