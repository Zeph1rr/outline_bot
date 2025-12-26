from typing import List

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    # APP SETTINGS
    debug_level: str = "INFO"
    database_url: SecretStr

    # BOT SETTINGS
    bot_token: SecretStr
    admin_ids: List[int] = []

    model_config = SettingsConfigDict(
        env_file=".env", env_prefix="", case_sensitive=False
    )

    @field_validator("admin_ids", mode="before")
    @classmethod
    def parse_admin_ids(cls, v):
        """
        Преобразуем строку "id1,id2,id3" из .env в List[int]
        """
        if isinstance(v, str):
            return [int(i.strip()) for i in v.split(",") if i.strip()]
        if isinstance(v, int):
            return [v]
        return v


config = Config()
