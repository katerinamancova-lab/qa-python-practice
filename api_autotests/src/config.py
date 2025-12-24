import os
BASE_URL = os.getenv("BASE_URL", "https://reqres.in").rstrip("/")
TIMEOUT = int(os.getenv("TIMEOUT", 10))
