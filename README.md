# kasumi-watch-media

霞が関ウォッチ（@kasumi_watch）の Instagram と Threads の投稿に使う**画像だけ**を置く場所です（Threadsは12/13から）。
Instagram の公式API は、画像を「誰でも開けるURL」から取りに来るため、このリポジトリは公開にしています。
コードや下書き、鍵（トークン）はここに置きません（本体は非公開の kasumigaseki-watch）。

## しくみ
1. 毎朝の取り込み（本体の `scripts/import-muse.mjs`）が、検査に通った下書きのカード画像を `inbox/<日付>/` に入れる（PNG か JPEG）。
2. `.github/workflows/convert.yml` が `convert.py` で JPEG に変え、`ig/<日付>/<名前>.jpg` に置く。
   - Instagram が受け付けるのは JPEG だけ。縦横比は 4:5〜1.91:1 に収まるよう、はみ出す画像は余白を足す。
3. 本体の投稿役が `https://raw.githubusercontent.com/kenmorowork/kasumi-watch-media/main/ig/<日付>/<名前>.jpg` を Instagram に渡す。

ここにある画像は、投稿される前から誰でも見られます。人の確認が要るカードは入れません。

## 置き方のきまり（08:15の確認が守ること）
- 置く先：`inbox/<日付>/`。`<日付>` は下書きファイルの `updated`（例 `2026-12-13`、なければその日の日本時間の日付）。
- 対象：検査（qa）に通った下書きのうち、`card` か `igImages` に画像ファイル名があるもの（Threadsにも使うので `ig` が無くても入れる）。人の確認が要るカードは入れない。
- ファイル名：下書きに `igImages` があればその名前、`card` がファイル名ならその名前、どちらもなければ `<下書きのid>.png`（Museのいつもの名前）。フォルダ名は付けず、使える文字は英数字・`_`・`-`・`.` だけ。
- 形式：PNG か JPEG。カルーセルは1下書きにつき10枚まで。
- 消さない・上書きしない：同じ名前の `ig/<日付>/<名前>.jpg` があれば変換しない。
