# AIObjectDetector Sample Datasets（物体検出モデル学習用サンプルデータセット）

滋賀県南部産業技術共創センター（Southern Industrial Research Center of Shiga Prefecture）が開発した iOS / iPadOS アプリ **「AI物体検出カウンター」** のモデル構築検証用に作成したサンプルデータセットです。

各データセットは **Ultralytics YOLO** と **Apple Create ML** の両形式でそのまま学習できるよう構成されており、画像内の EXIF（GPS 位置情報等）はすべて削除済みです。

*English overview follows below.*

---

## ダウンロード（Releases）

データセットの ZIP ファイルは、本リポジトリの **Releases** ページからダウンロードできます：

👉 **[Releases ページへ（v1.0）](https://github.com/ai-shiga-irc-go-jp/AIObjectDetector-Datasets/releases)**

| データセット | ファイル名 | 画像枚数 | アノテーション数 | クラス | 備考 |
| :--- | :--- | ---: | ---: | :--- | :--- |
| **いちご熟度別検出** | `strawberry-dataset-v1.0.zip` | 73 枚 | 1,009 個 | 10 クラス（`01`〜`10`） | 協力：株式会社電農舎 |
| **ナット表裏検出** | `nut-r-dataset-v1.0.zip` | 7 枚 | 184 個 | 2 クラス（`nut`, `nut-r`） | 表裏判別サンプル |

---

## ZIP ファイルの構成

各 ZIP を解凍すると、以下のように YOLO・Create ML 両対応のフォルダが展開されます：

```text
<dataset>-v1.0/
├── README.md            # データ詳細・クラス内訳・使い方
├── LICENSE              # CC BY 4.0 ライセンス
├── dataset.yaml         # Ultralytics YOLO 用設定ファイル
├── images/              # EXIF(GPS)削除済み JPEG 画像 + Create ML 用 annotations.json
└── labels/              # YOLO 形式アノテーション (.txt)
```

### 使い方
- **Apple Create ML**：「Object Detection」プロジェクトを作成し、`images/` フォルダをそのまま Training Data へドラッグ＆ドロップするだけで学習できます。
- **Ultralytics YOLO**：`dataset.yaml` を指定して学習できます（例：`yolo detect train data=dataset.yaml model=yolo26n.pt epochs=100 imgsz=640`）。
- 独自データセットで YOLO 形式から Create ML 形式へ変換したい場合は、同梱の [scripts/yolo_to_createml.py](./scripts/yolo_to_createml.py) も利用できます。

---

## 関連リンク

- **アプリ本体リポジトリ（MIT License）**：https://github.com/ai-shiga-irc-go-jp/AIObjectDetector
- **App Store（日本）**：https://apps.apple.com/jp/app/id6842843089
- **App Store（US / English）**：https://apps.apple.com/us/app/id6842843089
- **公式紹介ページ**：https://www.shiga-irc.go.jp/research_develop/outcome/iosaiapp/aiobjectdetector

---

## ライセンス・クレジット

- 本リポジトリ内のデータセットは **Creative Commons Attribution 4.0 International (CC BY 4.0)** ライセンスのもとで公開されています（詳細は [LICENSE](./LICENSE) を参照）。
- **いちごデータセット協力**：株式会社電農舎（Dennosha Co., Ltd.）
- 本データセットは無保証で提供され、利用により生じた損害について当センターおよび協力機関は一切の責任を負いません。

---

# English Overview

Sample object detection datasets created by the **Southern Industrial Research Center of Shiga Prefecture** for training and testing CoreML models with **AI Object Detection Counter**.

- **Download**: Get `strawberry-dataset-v1.0.zip` (73 images, 1,009 boxes, 10 ripeness classes — *in collaboration with Dennosha Co., Ltd.*) and `nut-r-dataset-v1.0.zip` (7 images, 184 boxes, `nut` / `nut-r`) from the **[Releases](https://github.com/ai-shiga-irc-go-jp/AIObjectDetector-Datasets/releases)** page.
- **Dual Format Ready**: Each archive contains EXIF/GPS-stripped JPEGs, YOLO labels (`labels/*.txt` + `dataset.yaml`), and Apple Create ML annotations (`images/annotations.json`).
- **License**: [CC BY 4.0](./LICENSE) — please provide attribution when sharing or adapting.
