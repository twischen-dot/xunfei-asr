from setuptools import setup, find_packages

setup(
    name="xunfei-asr",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "websocket-client>=1.9.0",
        "click>=8.1.0",
        "pyyaml>=6.0",
        "python-dotenv>=1.0.0",
        "tqdm>=4.66.0",
    ],
    entry_points={
        "console_scripts": [
            "xunfei-asr=xunfei_asr.cli:cli",
        ],
    },
    author="Your Name",
    description="科大讯飞语音识别 Python SDK",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/xunfei-asr",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
    ],
    python_requires=">=3.7",
)
