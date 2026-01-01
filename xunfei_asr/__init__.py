"""科大讯飞语音识别 Python SDK"""

__version__ = "0.1.0"

from .client import XunfeiASR
from .config import Config

__all__ = ["XunfeiASR", "Config"]
