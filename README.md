# Omnilingual ASR サンプルアプリケーション

このリポジトリは、[facebookresearch/omnilingual-asr](https://github.com/facebookresearch/omnilingual-asr) を使用した、1,600以上の言語をサポートする音声認識システムのシンプルなサンプルアプリケーションです。

## 特徴

- **1,600以上の言語対応**: 英語、日本語、中国語など、世界中の言語を認識
- **3つのモデルから選択可能**:
  - `omniASR_W2V_3B`: 自己教師あり学習モデル
  - `omniASR_CTC_3B`: 高速ASRモデル (32倍速)
  - `omniASR_LLM_3B`: 言語条件付きASRモデル (最高精度)
- **シンプルなCLI**: コマンドラインから簡単に実行可能
- **インタラクティブモード**: 対話的にモデルと音声ファイルを選択

## システム要件

### ハードウェア要件

| モデル | ストレージ | VRAM | 推論速度 |
|--------|-----------|------|---------|
| omniASR_W2V_3B | 12GB | - | - |
| omniASR_CTC_3B | 12GB | ~8GB | 32倍速 |
| omniASR_LLM_3B | 17GB | ~10GB | リアルタイム |

### ソフトウェア要件

- Python 3.8以上
- CUDA対応GPU (推奨)
- libsndfile (システム依存性)

## インストール

### 1. システム依存関係のインストール

#### macOS
```bash
brew install libsndfile
```

#### Ubuntu/Debian
```bash
sudo apt-get install libsndfile1
```

#### CentOS/RHEL
```bash
sudo yum install libsndfile
```

### 2. Pythonパッケージのインストール

```bash
# リポジトリをクローン
git clone <このリポジトリのURL>
cd omnilingual-asr-sampleapp

# 依存関係をインストール
pip install -r requirements.txt
```

## 使用方法

### 基本的な使い方

#### 1. インタラクティブモード（推奨）

```bash
python simple_asr.py
```

対話形式でモデル、音声ファイル、言語を選択できます。

#### 2. コマンドライン引数で指定

```bash
# 英語の音声を認識
python simple_asr.py \
  --model omniASR_LLM_3B \
  --audio sample_audio/english.wav \
  --lang eng_Latn

# 日本語の音声を認識
python simple_asr.py \
  --model omniASR_LLM_3B \
  --audio sample_audio/japanese.wav \
  --lang jpn_Jpan
```

### コマンドラインオプション

```
オプション:
  --model {omniASR_W2V_3B,omniASR_CTC_3B,omniASR_LLM_3B}
                        使用するモデル
  --audio AUDIO         音声ファイルのパス
  --lang LANG           言語コード (デフォルト: eng_Latn)
  --batch-size BATCH_SIZE
                        バッチサイズ (デフォルト: 1)
  --list-languages      サポート言語の例を表示
```

### サポート言語の確認

```bash
# サポート言語の例を表示
python simple_asr.py --list-languages
```

主な言語コード:
- `eng_Latn`: 英語 (ラテン文字)
- `jpn_Jpan`: 日本語 (日本語文字)
- `cmn_Hans`: 中国語 (簡体字)
- `spa_Latn`: スペイン語
- `fra_Latn`: フランス語
- `deu_Latn`: ドイツ語
- `kor_Hang`: 韓国語 (ハングル)

## サンプル音声の準備

### 方法1: ダウンロードスクリプトを使用

```bash
python download_sample_audio.py
```

### 方法2: 手動で準備

1. `sample_audio/` ディレクトリを作成
2. 音声ファイル（WAV, FLAC, MP3など）を配置
3. **重要**: 音声ファイルは40秒以下である必要があります

```bash
mkdir sample_audio
# 音声ファイルをコピー
cp /path/to/your/audio.wav sample_audio/
```

### 音声ファイルの要件

- **長さ**: 40秒以下 (現在の制限)
- **形式**: WAV, FLAC, MP3など
- **サンプリングレート**: 16kHz推奨
- **チャンネル**: モノラル推奨

## 実行例

### 例1: 英語の音声を高速モデルで認識

```bash
python simple_asr.py \
  --model omniASR_CTC_3B \
  --audio sample_audio/english.wav \
  --lang eng_Latn
```

### 例2: 日本語の音声を高精度モデルで認識

```bash
python simple_asr.py \
  --model omniASR_LLM_3B \
  --audio sample_audio/japanese.wav \
  --lang jpn_Jpan
```

### 例3: インタラクティブモードで実行

```bash
python simple_asr.py

# 対話形式で以下を選択:
# 1. モデルを選択 (1-3)
# 2. 音声ファイルのパスを入力
# 3. 言語コードを入力
```

## モデルの選び方

### omniASR_W2V_3B
- **用途**: 自己教師あり学習の研究や実験
- **特徴**: 基礎モデル
- **推奨**: 研究目的

### omniASR_CTC_3B
- **用途**: 高速な音声認識が必要な場合
- **特徴**: 32倍速の推論速度
- **推奨**: リアルタイムアプリケーション、大量処理

### omniASR_LLM_3B (推奨)
- **用途**: 最高精度が必要な場合
- **特徴**: 言語条件付き、最も正確
- **推奨**: 一般的な音声認識タスク

## トラブルシューティング

### エラー: "omnilingual-asr がインストールされていません"

```bash
pip install -r requirements.txt
```

### エラー: "ファイルが見つかりません"

音声ファイルのパスが正しいか確認してください:

```bash
ls -la sample_audio/
```

### エラー: "CUDA out of memory"

- より小さいモデルを使用
- バッチサイズを1に設定
- GPUメモリを確保

### 初回実行が遅い

初回実行時はモデルのダウンロードが必要です（12-17GB）。
ダウンロード後は高速に動作します。

## プログラムから使用する

Python プログラムから直接使用する例:

```python
from omnilingual_asr.models.inference.pipeline import ASRInferencePipeline

# モデルをロード
pipeline = ASRInferencePipeline(model_card="omniASR_LLM_3B")

# 音声を文字起こし
audio_files = ["sample_audio/english.wav"]
languages = ["eng_Latn"]
transcriptions = pipeline.transcribe(audio_files, lang=languages, batch_size=1)

print(transcriptions[0])
```

## ファイル構成

```
omnilingual-asr-sampleapp/
├── README.md                    # このファイル
├── requirements.txt             # Python依存関係
├── simple_asr.py               # メインアプリケーション
├── download_sample_audio.py    # サンプル音声ダウンロード
└── sample_audio/               # 音声ファイル格納ディレクトリ
    └── (音声ファイル)
```

## 参考資料

- [Omnilingual ASR 公式リポジトリ](https://github.com/facebookresearch/omnilingual-asr)
- [HuggingFace デモ](https://huggingface.co/spaces/facebook/omnilingual-asr)
- [サポート言語一覧](https://github.com/facebookresearch/omnilingual-asr#supported-languages)

## ライセンス

このサンプルアプリケーションはMITライセンスの下で提供されています。
Omnilingual ASR本体はApache 2.0ライセンスです。

## 注意事項

- 音声ファイルは現在40秒以下の制限があります
- 初回実行時は大きなモデルファイルのダウンロードが必要です
- GPU使用を推奨しますが、CPUでも動作します（遅くなります）

## サポート

問題が発生した場合:
1. このREADMEのトラブルシューティングセクションを確認
2. [公式リポジトリのIssues](https://github.com/facebookresearch/omnilingual-asr/issues)を確認
3. システム要件を満たしているか確認
