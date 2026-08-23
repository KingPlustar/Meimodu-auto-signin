import os
from urllib.parse import urljoin

from dotenv import load_dotenv

from schemas.config import ApiConfig, RequestConfig

load_dotenv()


class UserConfig:
    EMAIL = os.getenv("EMAIL", "")
    PASSWORD = os.getenv("PASSWORD", "")
    COOKIE = os.getenv("COOKIE", "")
    
    ANONYMOUS = os.getenv("ANONYMOUS", "")


PERMANENT_URL = "https://www.sexyai.ai/" # 长期地址，自2026/4/18起从`.top`更改为`.ai`
TARGET_URL = os.getenv("TARGET_URL") or PERMANENT_URL # Meimodu官网，可更换为其他域名，如 https://www.meimoai8.com/


REQUEST_CONFIG: RequestConfig = {
    "timeout": 10,
    # "retries": 3, # 设置重试次数似乎会导致 cloudscraper 处理挑战失败
    "headers": {
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "Referer": TARGET_URL,
        "Cookie": UserConfig.COOKIE,
    }
}


API_CONFIG: ApiConfig = {
    "base_url": urljoin(TARGET_URL, "/api"),
    "endpoints": {
        "login": "/user/login",
        "sign-in": "/user/sign-in",
        "info": "/user/info",
    }
}