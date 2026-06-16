from split_settings.tools import include
from dotenv import load_dotenv

load_dotenv()

include(
    "base.py",
    "database.py",
    "security.py",
)
