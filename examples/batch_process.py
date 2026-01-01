#!/usr/bin/env python3
"""批量处理示例"""

from xunfei_asr import XunfeiASR
from pathlib import Path
from tqdm import tqdm

client = XunfeiASR.from_env()

# 批量处理目录中的所有音频文件
input_dir = Path("audio_files")
output_file = "results.txt"

audio_files = list(input_dir.glob("*.wav"))
results = []

print(f"找到 {len(audio_files)} 个音频文件")

with tqdm(total=len(audio_files), desc="处理中") as pbar:
    for audio_file in audio_files:
        try:
            result = client.recognize_file(str(audio_file))
            results.append(f"{audio_file.name}: {result}")
            pbar.set_postfix({"当前": audio_file.name})
        except Exception as e:
            results.append(f"{audio_file.name}: 错误 - {e}")
        pbar.update(1)

# 保存结果
with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(results))

print(f"\n完成！结果已保存到: {output_file}")
