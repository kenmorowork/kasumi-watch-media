# kasumi-watch-media

霞が関ウォッチ（@kasumi_watch）の Instagram 投稿に使う**画像だけ**を置く場所です。
Instagram の公式API は、画像を「誰でも開けるURL」から取りに来るため、このリポジトリは公開にしています。
コードや下書き、鍵（トークン）はここに置きません（本体は非公開の kasumigaseki-watch）。

## しくみ
1. 毎朝の確認（08:15）が、検査に通った Instagram 向けの下書きのカード画像を `inbox/<日付>/` に入れる（PNG か JPEG）。
2. `.github/workflows/convert.yml` が `convert.py` で JPEG に変え、`ig/<日付>/<名前>.jpg` に置く。
   - Instagram が受け付けるのは JPEG だけ。縦横比は 4:5〜1.91:1 に収まるよう、はみ出す画像は余白を足す。
3. 本体の投稿役が `https://raw.githubusercontent.com/kenmorowork/kasumi-watch-media/main/ig/<日付>/<名前>.jpg` を Instagram に渡す。

ここにある画像は、投稿される前から誰でも見られます。人の確認が要るカードは入れません。
