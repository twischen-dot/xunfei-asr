import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    def __init__(self, config_file=None):
        self.app_id = None
        self.api_key = None
        self.api_secret = None

        if config_file and Path(config_file).exists():
            self._load_from_file(config_file)
        else:
            self._load_from_env()

    def _load_from_file(self, config_file):
        with open(config_file, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
            xunfei = config.get('xunfei', {})
            self.app_id = xunfei.get('app_id')
            self.api_key = xunfei.get('api_key')
            self.api_secret = xunfei.get('api_secret')

    def _load_from_env(self):
        self.app_id = os.getenv('XUNFEI_APP_ID')
        self.api_key = os.getenv('XUNFEI_API_KEY')
        self.api_secret = os.getenv('XUNFEI_API_SECRET')

    def validate(self):
        if not all([self.app_id, self.api_key, self.api_secret]):
            raise ValueError("Missing API credentials. Set environment variables or provide config file.")
        return True
