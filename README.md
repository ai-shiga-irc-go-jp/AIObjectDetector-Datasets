# AIObjectDetector Sample Datasets（物体検出モデル学習用サンプルデータセット）

滋賀県南部産業技術共創センター（Southern Industrial Research Center of Shiga Prefecture）が開発した iOS / iPadOS アプリ **「AI物体検出カウンター」** のモデル構築検証用に作成したサンプルデータセットです。

各データセットは **Ultralytics YOLO** と **Apple Create ML** の両形式でそのまま学習できるよう構成されています。

*English overview follows below.*

---

## ダウンロード（Releases）

データセットの ZIP ファイルは、本リポジトリの **Releases** ページからダウンロードできます：

👉 **[Releases ページへ（v1.0）](https://github.com/ai-shiga-irc-go-jp/AIObjectDetector-Datasets/releases)**

| データセット | ファイル名 | 画像枚数 | アノテーション数 | クラス | 備考 |
| :--- | :--- | ---: | ---: | :--- | :--- |
| **いちご熟度別検出** | `strawberry-dataset-v1.0.zip` | 73 枚 | 1,009 個 | 10 クラス（`01`〜`10`） | 協力：株式会社電農舎 |
| **ナット表裏検出** | `nut-r-dataset-v1.0.zip` | 7 枚 | 184 個 | 2 クラス（`nut`, `nut-r`） | 表裏判別サンプル |

### アプリ動作確認用テスト素材（単体ダウンロード）

「AI物体検出カウンター」アプリの動画・静止画カウント機能をすぐにお試しいただけるテスト素材も、同じ **Releases** ページから単体ファイルとしてダウンロードできます（ZIP 解凍不要・メタデータ／音声削除済み）：

| 用途 | ファイル名 | 形式・仕様 | 正解数の目安 | 備考 |
| :--- | :--- | :--- | :--- | :--- |
| **いちご連続カウント用テスト動画** | `strawberry-test-video.mp4` | MP4（H.264 / 1920×1080 / 約 13 秒 / 無音 / 約 17 MB） | 合計 99 個 | 協力：株式会社電農舎 |
| **ナット表裏カウント用テスト静止画** | `nut-r-test-image.jpg` | JPEG（1620×1080 / 約 0.6 MB） | 表 24 個 / 裏 26 個（計 50 個） | 表裏判別サンプル |

---

## ZIP ファイルの構成

各 ZIP を解凍すると、以下のように YOLO・Create ML 両対応のフォルダが展開されます：

```text
<dataset>-v1.0/
├── README.md            # データ詳細・クラス内訳・使い方
├── LICENSE              # CC BY 4.0 ライセンス
├── dataset.yaml         # Ultralytics YOLO 用設定ファイル
├── classes.txt          # X-AnyLabeling 等での YOLO 読み込み用クラス一覧
├── images/              # EXIF(GPS)削除済み JPEG 画像 + Create ML 用 annotations.json
└── labels/              # YOLO 形式アノテーション (.txt)
```

### 使い方
- **Apple Create ML**：「Object Detection」プロジェクトを作成し、`images/` フォルダをそのまま Training Data へドラッグ＆ドロップするだけで学習できます。
- **Ultralytics YOLO**：`dataset.yaml` を指定して学習できます（例：`yolo detect train data=dataset.yaml model=yolo26n.pt epochs=100 imgsz=640`）。
- **X-AnyLabeling**：`images/` フォルダを開いたあと、メニューの **Upload → Upload YOLO-HBB Annotations** で `classes.txt` と `labels/` フォルダを指定するとアノテーションを読み込めます。
- 独自データセットで YOLO 形式から Create ML 形式へ変換したい場合は、同梱の [scripts/yolo_to_createml.py](./scripts/yolo_to_createml.py) も利用できます。

---

## 関連リンク

- **アプリ本体リポジトリ（MIT License）**：https://github.com/ai-shiga-irc-go-jp/AIObjectDetector
- **App Store（日本）**：https://apps.apple.com/jp/app/id6842843089
- **App Store（US / English）**：https://apps.apple.com/us/app/id6842843089
- **公式紹介ページ**：https://www.shiga-irc.go.jp/research_develop/outcome/iosaiapp/aiobjectdetector

---

## ライセンス・クレジット

- 本リポジトリ内のデータセットおよびテスト素材は **Creative Commons Attribution 4.0 International (CC BY 4.0)** ライセンスのもとで公開されています（詳細は [LICENSE](./LICENSE) を参照）。
- **いちごデータセット・テスト動画協力**：株式会社電農舎（Dennosha Co., Ltd.）
- 本データセットおよびテスト素材は無保証で提供され、利用により生じた損害について当センターおよび協力機関は一切の責任を負いません。

---

# English Overview

Sample object detection datasets created by the **Southern Industrial Research Center of Shiga Prefecture** for training and testing CoreML models with **AI Object Detection Counter**.

- **Download (Training Datasets)**: Get `strawberry-dataset-v1.0.zip` (73 images, 1,009 boxes, 10 ripeness classes — *in collaboration with Dennosha Co., Ltd.*) and `nut-r-dataset-v1.0.zip` (7 images, 184 boxes, `nut` / `nut-r`) from the **[Releases](https://github.com/ai-shiga-irc-go-jp/AIObjectDetector-Datasets/releases)** page.
- **Download (App Test Media)**: Standalone metadata-stripped test samples are also available on the same **[Releases](https://github.com/ai-shiga-irc-go-jp/AIObjectDetector-Datasets/releases)** page for immediate testing in the iOS/iPadOS app — `strawberry-test-video.mp4` (13 s silent 1080p MP4, ground truth: 99 strawberries, *in collaboration with Dennosha Co., Ltd.*) and `nut-r-test-image.jpg` (1620×1080 JPEG, ground truth: 24 front / 26 back).
- **Dual Format Ready**: Each training archive contains EXIF/GPS-stripped JPEGs, YOLO labels (`labels/*.txt` + `dataset.yaml`), and Apple Create ML annotations (`images/annotations.json`).
- **License**: [CC BY 4.0](./LICENSE) — please provide attribution when sharing or adapting.
