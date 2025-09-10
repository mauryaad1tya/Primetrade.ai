from functools import lru_cache
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    api_key: str | None = Field(default=None, alias="BINANCE_API_KEY")
    api_secret: str | None = Field(default=None, alias="BINANCE_API_SECRET")
    testnet: bool = Field(default=True, alias="BINANCE_TESTNET")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    log_file: str = Field(default="bot.log", alias="LOG_FILE")
    recv_window: int = Field(default=5000, alias="RECV_WINDOW")

    class Config:
        populate_by_name = True

@lru_cache
def get_settings() -> Settings:
    return Settings(**os.environ)
