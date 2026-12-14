# いちご熟度別検出データセット (Strawberry Ripeness Detection Dataset)

いちご棚に実るいちごを熟度 10 段階（`01`〜`10`）でアノテーションした物体検出用サンプルデータセットです。  
**作成**：滋賀県南部産業技術共創センター  
**協力**：株式会社電農舎（Dennosha Co., Ltd.）

---

## データ概要

| 項目 | 内容 |
| :--- | :--- |
| 画像枚数 | 73 枚（4032 × 3024 px, JPEG, EXIF/GPS 削除済み） |
| アノテーション総数 | 1,009 個 |
| クラス数 | 10 クラス（熟度 `01` 〜 `10`） |
| 対応形式 | Ultralytics YOLO（`labels/*.txt` + `dataset.yaml` + `classes.txt`） / Apple Create ML（`images/annotations.json`） |
| ライセンス | CC BY 4.0（出典明記で商用含め利用可） |

### クラス別アノテーション数

| クラスID | ラベル | 件数 |
| :---: | :---: | ---: |
| 0 | `01` | 131 |
| 1 | `02` | 219 |
| 2 | `03` | 211 |
| 3 | `04` | 98 |
| 4 | `05` | 56 |
| 5 | `06` | 47 |
| 6 | `07` | 44 |
| 7 | `08` | 73 |
| 8 | `09` | 66 |
| 9 | `10` | 64 |
| **合計** | | **1,009** |

---

## 使い方

### Apple Create ML で学習する場合
1. ZIP を解凍します。
2. Create ML で「Object Detection」プロジェクトを作成し、解凍フォルダ内の **`images/`** フォルダ（`annotations.json` 同梱）をそのまま **Training Data** にドラッグ＆ドロップして学習を開始します。

### Ultralytics YOLO で学習する場合
1. ZIP を解凍します。
2. 解凍フォルダ内の `dataset.yaml` を指定して学習を実行します：
   ```bash
   yolo detect train data=dataset.yaml model=yolo26n.pt epochs=100 imgsz=640
   ```

### X-AnyLabeling でアノテーションを確認・編集する場合
1. X-AnyLabeling で **File → Open Dir** から解凍フォルダ内の **`images/`** を開きます。
2. メニューの **Upload → Upload YOLO-HBB Annotations** を選び、クラス一覧に **`classes.txt`**、ラベルフォルダに **`labels/`** を指定すると枠が読み込まれます。

### アプリ動作確認用テスト動画
Releases ページにて、単体の動作確認用動画 **`strawberry-test-video.mp4`**（1920 × 1080 px / 約 13 秒 / 無音 / GPS・メタデータ削除済み / 正解数の目安：合計 99 個 / 協力：株式会社電農舎）も配布しています。「AI物体検出カウンター」アプリの「動画ファイルカウント」からそのまま読み込んでテストできます。

---

## クレジット・ライセンス

- 本データセットは **CC BY 4.0** ライセンスで公開されています（詳細は `LICENSE` を参照）。
- 利用時のクレジット表記例：  
  `滋賀県南部産業技術共創センター（協力：株式会社電農舎） / Southern Industrial Research Center of Shiga Prefecture (in collaboration with Dennosha Co., Ltd.)`
