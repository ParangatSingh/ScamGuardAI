import os
from dotenv import load_dotenv


load_dotenv()

class Config:
    """
    Configuration class to securely access environment variables.
    """

    API_KEY = os.getenv("API_KEY")


    ENVIRONMENT = os.getenv("ANOTHER_SETTING", "production") 

    if API_KEY is None:
        raise ValueError(
            "CRITICAL ERROR: API_KEY is not set in the environment or .env file."
        )

settings = Config()