#!/usr/bin/env python3
"""
Omnilingual ASR サンプルアプリケーション

3つのモデル（omniASR_W2V_3B, omniASR_LLM_3B, omniASR_CTC_3B）を選択して
音声認識を実行できるシンプルなCLIアプリケーションです。
"""

import argparse
import os
import sys
from pathlib import Path

try:
    from omnilingual_asr.models.inference.pipeline import ASRInferencePipeline
    from omnilingual_asr.models.wav2vec2_llama.lang_ids import supported_langs
except ImportError:
    print("Error: omnilingual-asr がインストールされていません。")
    print("以下のコマンドでインストールしてください:")
    print("  pip install -r requirements.txt")
    sys.exit(1)


# 利用可能なモデル
AVAILABLE_MODELS = {
    "1": {"name": "omniASR_W2V_3B", "description": "自己教師あり学習モデル (3B)", "size": "12GB"},
    "2": {"name": "omniASR_CTC_3B", "description": "高速ASRモデル (3B, 32倍速)", "size": "12GB", "vram": "~8GB"},
    "3": {"name": "omniASR_LLM_3B", "description": "言語条件付きASRモデル (3B, 最高精度)", "size": "17GB", "vram": "~10GB"},
}


def display_models():
    """利用可能なモデルを表示"""
    print("\n=== 利用可能なモデル ===")
    for key, model in AVAILABLE_MODELS.items():
        vram_info = f", VRAM: {model.get('vram', 'N/A')}" if 'vram' in model else ""
        print(f"  [{key}] {model['name']}")
        print(f"      {model['description']}")
        print(f"      サイズ: {model['size']}{vram_info}")
    print()


def display_supported_languages():
    """サポートされている言語の例を表示"""
    print("\n=== サポート言語の例 (全1,600言語以上) ===")
    print("  eng_Latn : 英語 (ラテン文字)")
    print("  jpn_Jpan : 日本語 (日本語文字)")
    print("  cmn_Hans : 中国語 (簡体字)")
    print("  spa_Latn : スペイン語 (ラテン文字)")
    print("  fra_Latn : フランス語 (ラテン文字)")
    print("  deu_Latn : ドイツ語 (ラテン文字)")
    print("  kor_Hang : 韓国語 (ハングル)")
    print(f"\n  全サポート言語数: {len(supported_langs)} 言語")
    print()


def select_model():
    """モデルを選択"""
    display_models()
    while True:
        choice = input("モデルを選択してください [1-3]: ").strip()
        if choice in AVAILABLE_MODELS:
            return AVAILABLE_MODELS[choice]["name"]
        print("無効な選択です。1, 2, 3 のいずれかを選択してください。")


def transcribe_audio(model_name, audio_path, language="eng_Latn", batch_size=1):
    """
    音声ファイルを文字起こし

    Args:
        model_name: 使用するモデル名
        audio_path: 音声ファイルのパス
        language: 言語コード (デフォルト: eng_Latn)
        batch_size: バッチサイズ
    """
    print(f"\n=== 音声認識を開始 ===")
    print(f"モデル: {model_name}")
    print(f"音声ファイル: {audio_path}")
    print(f"言語: {language}")
    print(f"\nモデルをロード中... (初回は時間がかかります)")

    try:
        # パイプラインの初期化
        pipeline = ASRInferencePipeline(model_card=model_name)

        print("音声を文字起こし中...")

        # 文字起こし実行
        transcriptions = pipeline.transcribe(
            [audio_path],
            lang=[language],
            batch_size=batch_size
        )

        print("\n=== 結果 ===")
        for i, transcription in enumerate(transcriptions):
            print(f"[{i+1}] {transcription}")
        print()

        return transcriptions

    except Exception as e:
        print(f"\nエラーが発生しました: {e}")
        import traceback
        traceback.print_exc()
        return None


def main():
    parser = argparse.ArgumentParser(
        description="Omnilingual ASR サンプルアプリケーション",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  # インタラクティブモード
  python simple_asr.py

  # コマンドライン引数で指定
  python simple_asr.py --model omniASR_LLM_3B --audio sample.wav --lang eng_Latn

  # 日本語の音声を認識
  python simple_asr.py --model omniASR_LLM_3B --audio japanese.wav --lang jpn_Jpan
        """
    )

    parser.add_argument(
        "--model",
        choices=["omniASR_W2V_3B", "omniASR_CTC_3B", "omniASR_LLM_3B"],
        help="使用するモデル"
    )

    parser.add_argument(
        "--audio",
        help="音声ファイルのパス"
    )

    parser.add_argument(
        "--lang",
        default="eng_Latn",
        help="言語コード (デフォルト: eng_Latn)"
    )

    parser.add_argument(
        "--batch-size",
        type=int,
        default=1,
        help="バッチサイズ (デフォルト: 1)"
    )

    parser.add_argument(
        "--list-languages",
        action="store_true",
        help="サポート言語の例を表示"
    )

    args = parser.parse_args()

    print("\n" + "="*60)
    print("  Omnilingual ASR サンプルアプリケーション")
    print("  1,600以上の言語をサポートする音声認識システム")
    print("="*60)

    # 言語リストの表示
    if args.list_languages:
        display_supported_languages()
        print("全言語のリストを表示:")
        print("  from omnilingual_asr.models.wav2vec2_llama.lang_ids import supported_langs")
        print("  print(supported_langs)")
        return

    # モデルの選択
    if args.model:
        model_name = args.model
        print(f"\n選択されたモデル: {model_name}")
    else:
        model_name = select_model()

    # 音声ファイルの選択
    if args.audio:
        audio_path = args.audio
    else:
        print("\n音声ファイルのパスを入力してください:")
        print("  (例: sample_audio/english.wav)")
        audio_path = input("パス: ").strip()

    # ファイルの存在確認
    if not os.path.exists(audio_path):
        print(f"\nエラー: ファイルが見つかりません: {audio_path}")
        print("\nサンプル音声をダウンロードするには:")
        print("  python download_sample_audio.py")
        sys.exit(1)

    # 言語の選択
    if not args.audio:  # インタラクティブモードの場合
        display_supported_languages()
        lang_input = input(f"言語コードを入力してください (デフォルト: {args.lang}): ").strip()
        language = lang_input if lang_input else args.lang
    else:
        language = args.lang

    # 文字起こし実行
    transcriptions = transcribe_audio(
        model_name=model_name,
        audio_path=audio_path,
        language=language,
        batch_size=args.batch_size
    )

    if transcriptions:
        print("✓ 文字起こしが完了しました！")
    else:
        print("✗ 文字起こしに失敗しました。")
        sys.exit(1)


if __name__ == "__main__":
    main()
