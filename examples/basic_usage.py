#!/usr/bin/env python3
"""基础使用示例"""

from xunfei_asr import XunfeiASR

# 方式1: 从环境变量加载配置
client = XunfeiASR.from_env()

# 方式2: 从配置文件加载
# client = XunfeiASR.from_config("config.yaml")

# 方式3: 直接传入参数
# client = XunfeiASR(
#     app_id="your_app_id",
#     api_key="your_api_key",
#     api_secret="your_api_secret"
# )

# 识别音频文件
audio_file = "test.wav"
result = client.recognize_file(audio_file)

print("识别结果:")
print(result)
