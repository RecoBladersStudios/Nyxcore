import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
@dataclass(frozen=True)
class Settings:
    app_name: str = "NYXCORE N27"
    engine_name: str = "CRYSTAL C27"
    model_base_url: str = os.getenv("NYXCORE_MODEL_BASE_URL", "").strip().rstrip("/")
    model_api_key: str = os.getenv("NYXCORE_MODEL_API_KEY", "").strip()
    model_name: str = os.getenv("NYXCORE_MODEL_NAME", "").strip()
    temperature: float = float(os.getenv("NYXCORE_TEMPERATURE", "0.7"))
    max_tokens: int = int(os.getenv("NYXCORE_MAX_TOKENS", "800"))
    data_dir: Path = Path(os.getenv("NYXCORE_DATA_DIR", "data"))
    max_history: int = int(os.getenv("NYXCORE_MAX_HISTORY", "20"))
settings = Settings()
