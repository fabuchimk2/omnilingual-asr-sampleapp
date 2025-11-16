#!/usr/bin/env python3
"""
サンプル音声ファイルをダウンロードするスクリプト

LibriVoxのパブリックドメイン音声を使用します。
"""

import os
import urllib.request
from pathlib import Path


# サンプル音声ファイル (短い音声サンプル)
SAMPLE_AUDIO_FILES = {
    "english.wav": {
        "url": "https://www2.cs.uic.edu/~i101/SoundFiles/BabyElephantWalk60.wav",
        "description": "英語サンプル音声 (約60秒)",
        "lang": "eng_Latn"
    },
    # 実際のテストには、40秒以下の音声ファイルが必要です
    # 以下は参考例です
}


def download_file(url, destination):
    """
    URLからファイルをダウンロード

    Args:
        url: ダウンロード元URL
        destination: 保存先パス
    """
    print(f"ダウンロード中: {url}")
    try:
        urllib.request.urlretrieve(url, destination)
        print(f"✓ 保存完了: {destination}")
        return True
    except Exception as e:
        print(f"✗ ダウンロード失敗: {e}")
        return False


def create_sample_audio_dir():
    """サンプル音声用のディレクトリを作成"""
    audio_dir = Path("sample_audio")
    audio_dir.mkdir(exist_ok=True)
    return audio_dir


def download_all_samples():
    """すべてのサンプル音声をダウンロード"""
    print("\n" + "="*60)
    print("  サンプル音声ファイルのダウンロード")
    print("="*60 + "\n")

    audio_dir = create_sample_audio_dir()

    if not SAMPLE_AUDIO_FILES:
        print("注意: サンプル音声URLが設定されていません。")
        print("\n手動で音声ファイルを準備する方法:")
        print("  1. sample_audio/ ディレクトリを作成")
        print("  2. 40秒以下の音声ファイル(.wav, .flac, .mp3など)を配置")
        print("  3. simple_asr.py でそのファイルを指定して実行")
        print("\n推奨される音声形式:")
        print("  - フォーマット: WAV, FLAC, MP3")
        print("  - 長さ: 40秒以下")
        print("  - サンプリングレート: 16kHz 推奨")
        return

    success_count = 0
    for filename, info in SAMPLE_AUDIO_FILES.items():
        print(f"\n{info['description']}")
        print(f"言語: {info['lang']}")

        destination = audio_dir / filename

        if destination.exists():
            print(f"  既に存在します: {destination}")
            success_count += 1
            continue

        if download_file(info['url'], str(destination)):
            success_count += 1

    print("\n" + "="*60)
    print(f"完了: {success_count}/{len(SAMPLE_AUDIO_FILES)} ファイル")
    print("="*60)

    if success_count > 0:
        print("\n使用例:")
        for filename, info in SAMPLE_AUDIO_FILES.items():
            if (audio_dir / filename).exists():
                print(f"  python simple_asr.py --model omniASR_LLM_3B \\")
                print(f"    --audio sample_audio/{filename} \\")
                print(f"    --lang {info['lang']}")
                break


def create_test_audio_info():
    """テスト用の音声ファイル情報を表示"""
    print("\n" + "="*60)
    print("  テスト用音声ファイルの準備方法")
    print("="*60 + "\n")

    print("以下の方法でテスト用音声を準備できます:\n")

    print("1. 自分で音声を録音:")
    print("   - 40秒以下の音声を録音")
    print("   - WAV形式で保存 (推奨: 16kHz, モノラル)")
    print("   - sample_audio/ディレクトリに保存\n")

    print("2. フリー音声素材サイトを利用:")
    print("   - Common Voice (https://commonvoice.mozilla.org/)")
    print("   - LibriSpeech (https://www.openslr.org/12)")
    print("   - 各種パブリックドメイン音声\n")

    print("3. テキスト音声変換で生成:")
    print("   - Google Cloud Text-to-Speech")
    print("   - Amazon Polly")
    print("   - その他のTTSサービス\n")

    print("音声ファイルの要件:")
    print("  ✓ 長さ: 40秒以下")
    print("  ✓ 形式: WAV, FLAC, MP3など")
    print("  ✓ サンプリングレート: 16kHz推奨")
    print("  ✓ チャンネル: モノラル推奨\n")


def main():
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--info":
        create_test_audio_info()
    else:
        download_all_samples()
        print("\n追加情報を表示するには:")
        print("  python download_sample_audio.py --info")


if __name__ == "__main__":
    main()
