class Settings:
    PROJECT_NAME: str = "FreshSupply Core Workflow System"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = "sqlite:///./fresh_supply.db"
    SECRET_KEY: str = "fresh-supply-secret-key-2026"

settings = Settings()
