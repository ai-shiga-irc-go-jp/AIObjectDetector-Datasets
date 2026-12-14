# ナット表裏検出データセット (Nut Orientation Detection Dataset)

コンテナ・部品計数を想定し、六角ナットの表・裏（`nut` / `nut-r`）をアノテーションした物体検出用サンプルデータセットです。  
**作成**：滋賀県南部産業技術共創センター

---

## データ概要

| 項目 | 内容 |
| :--- | :--- |
| 画像枚数 | 7 枚（5568 × 3712 px, JPEG, EXIF 削除済み） |
| アノテーション総数 | 184 個 |
| クラス数 | 2 クラス（`nut` / `nut-r`） |
| 対応形式 | Ultralytics YOLO（`labels/*.txt` + `dataset.yaml` + `classes.txt`） / Apple Create ML（`images/annotations.json`） |
| ライセンス | CC BY 4.0（出典明記で商用含め利用可） |

### クラス別アノテーション数

| クラスID | ラベル | 件数 |
| :---: | :---: | ---: |
| 0 | `nut` | 97 |
| 1 | `nut-r` | 87 |
| **合計** | | **184** |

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

### アプリ動作確認用テスト静止画
Releases ページにて、単体の動作確認用画像 **`nut-r-test-image.jpg`**（1620 × 1080 px / JPEG / EXIF 削除済み / 正解数の目安：表 24 個・裏 26 個、計 50 個）も配布しています。「AI物体検出カウンター」アプリの「静止画ファイルカウント」からそのまま読み込んでテストできます。

---

## クレジット・ライセンス

- 本データセットは **CC BY 4.0** ライセンスで公開されています（詳細は `LICENSE` を参照）。
- 利用時のクレジット表記例：  
  `滋賀県南部産業技術共創センター / Southern Industrial Research Center of Shiga Prefecture`
