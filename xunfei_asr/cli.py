import click
from pathlib import Path
from .client import XunfeiASR
from tqdm import tqdm

@click.group()
@click.version_option(version="0.1.0")
def cli():
    """科大讯飞语音识别命令行工具"""
    pass

@cli.command()
@click.argument('audio_file', type=click.Path(exists=True))
@click.option('--config', '-c', help='配置文件路径')
def recognize(audio_file, config):
    """识别单个音频文件"""
    try:
        client = XunfeiASR.from_config(config) if config else XunfeiASR.from_env()
        click.echo(f"正在识别: {audio_file}")
        result = client.recognize_file(audio_file)
        click.echo("\n识别结果:")
        click.echo(result)
    except Exception as e:
        click.echo(f"错误: {e}", err=True)

@cli.command()
@click.argument('input_dir', type=click.Path(exists=True))
@click.argument('output_file', type=click.Path())
@click.option('--config', '-c', help='配置文件路径')
def batch(input_dir, output_file, config):
    """批量处理音频文件"""
    try:
        client = XunfeiASR.from_config(config) if config else XunfeiASR.from_env()
        audio_files = list(Path(input_dir).glob('*.wav'))

        results = []
        with tqdm(total=len(audio_files), desc="处理中") as pbar:
            for audio_file in audio_files:
                result = client.recognize_file(str(audio_file))
                results.append(f"{audio_file.name}: {result}")
                pbar.update(1)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(results))

        click.echo(f"\n完成！结果已保存到: {output_file}")
    except Exception as e:
        click.echo(f"错误: {e}", err=True)

if __name__ == '__main__':
    cli()
