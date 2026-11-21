from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    MAIL_USERNAME: str
    MAIL_PASSWORD: str
    MAIL_FROM: str
    MAIL_FROM_NAME: str
    MAIL_SERVER: str
    MAIL_PORT:int
    ALLOWED_EMAIL_DOMAIN: str = ""
    TEST_DATABASE_URL: str = ""
    
    model_config = SettingsConfigDict(env_file=".env")
settings = Settings() 