# SULab 公式サイト

SULab がつくっているアプリを紹介する公式サイト。Astro + 静的書き出し。

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # dist/ に書き出し
npm run preview  # ビルド結果を確認
npm run assets   # OGP画像・favicon・ヘッダー用アバターを再生成
```

## 中身を編集する

### アプリを追加・編集する

`src/data/apps.ts` の `apps` 配列だけを編集すれば、トップページのカードも詳細ページ
（`/apps/<slug>`）も自動で増える（今の 13 本はそれぞれ専用の HP を持つ。下の「アプリの専用 HP」）。

```ts
{
  slug: 'new-app',          // URL になる（/apps/new-app）
  name: 'アプリ名',          // サイト上の正式名称
  tagline: '一行キャッチ',
  summary: '一覧カード用の短い説明（1〜2文）',
  description: '詳細ページ用の説明（数文）',
  features: [{ title: '機能名', body: '説明' }],
  kind: 'app',              // 'app'（既定）/ 'game'。将来ゲームが増えたら 'game' を付ける
  status: 'released',       // 'released' = 公開済み / 'development' = 開発中（現在は0本）
  icon: '/apps/new-app.png',// 画像が無ければ '' にすると頭文字のタイルが出る
  accent: '#5b8cff',        // カードのアクセントカラー
  appStoreUrl: '',          // 空ならボタンは表示されない
  notice: 'Android テスター募集中',  // 任意。カードと詳細ページにバッジで出る。不要なら行ごと消す
  screenshots: [],
  platforms: ['iOS'],
}
```

- `status: 'released'` → トップの「アプリ」に表示（分け方は下の「トップページ」）
- 現在は全13本が `status: 'released'`。開発中セクションはページから外してある
  （`status: 'development'` のアプリを足しても、今はどこにも表示されない）

### 涼葉の部屋（/suzuha/）

**2026-12-26 から、SULab のヘッダーとフッターのリンクを隠している**（所長）。`src/data/visibility.mjs` の `showSuzuha` を `true` にすると戻る。ページはそのまま開ける。

SULab の AI キャラクター「涼葉」の部屋。部屋の中は、サイト全体とは別の明るいテーマ
（`src/styles/room.css`。色は涼葉の浴衣の水色・白・帯の紺）。枠は `src/layouts/Room.astro`。

| ページ | 中身 |
|---|---|
| `/suzuha/` | 部屋のトップ。横長の絵（`public/suzuha/hero.webp`）に重ねたあいさつ・新しい記事・新しく飾った絵 |
| `/suzuha/profile/` | プロフィール（設定書にあることだけ。`src/data/suzuha.ts`） |
| `/suzuha/gallery/` と `/suzuha/gallery/<id>/` | ギャラリー。1 枚ずつ涼葉の一言と飾った日を出し、紹介の記事があればそこへつなぐ |
| `/suzuha/articles/` と `/suzuha/articles/<slug>/` | 記事 |
| `/suzuha/articles/category/<topicSlug>/` | カテゴリーごとの記事の一覧（2026-10-17）。`illustration`（イラスト紹介）と `dev`（開発の話の記事すべて・案内には出さない）は前からの URL として残す |

- 部屋のどのページにも、SULab のトップへのリンクと、涼葉の X への入口を置く。X の入口は
  `src/data/suzuha.ts` の `xHandle` が空のあいだは出さない
- 絵に「AI で作った絵です」の表記は付けない（2026-10-10 の c4d90e1 で、絵ごとの表記・部屋の下の一文・書き手の「AI」の印を外し、
  ページの下の小さな丸窓もなくした）。AI であることはプロフィールと自己紹介で伝える
- 丸窓（`src/components/room/RoundWindow.astro`）は、今はプロフィールのアイコンにだけ使う
- トップの横長の絵が無いあいだは、絵を出さずにあいさつだけを出す。ギャラリーに絵が 1 枚も無いあいだは「まだ絵を飾っていません」と出す
- 文字は丸ゴシック（部屋）と明朝（涼葉の言葉）。Web フォントは読み込まない

#### 記事を追加する

`src/content/articles/<slug>.md` を置くだけで、一覧（`/suzuha/articles`）と個別ページ（`/suzuha/articles/<slug>`）が増える。
ファイル名（拡張子なし）がそのまま URL になる（英小文字・数字・ハイフン）。

```md
---
title: 記事のタイトル
description: 一覧と OGP に出す短い説明（1〜2文）
date: 2026-10-09
---

本文（Markdown）
```

- 書き手は涼葉（`src/data/authors.ts`）。個別ページに涼葉の紹介（AI であること）を出す
- 記事の冒頭に「AI が下書きした」旨の一文は出さない（2026-10-09 運営者判断。AI であることはプロフィール・自己紹介・書き手の紹介で伝える）
- 普段は sns-marketing の確認画面の「承認してサイトに反映」が記事を書き込み、手元でコミットする（push はしない）。
  公開は `main` に push したとき（下の「公開」）


#### 記事のカテゴリー（2026-10-17）

記事の frontmatter に `topic`（カテゴリーの名前・日本語）と `topicSlug`（URL の名前・英小文字・数字・ハイフン）を組で書くと、
一覧と記事のページにカテゴリーが出て、`/suzuha/articles/category/<topicSlug>/` のカテゴリーごとの一覧に並ぶ。カテゴリーは涼葉が付ける
（sns-marketing の記事の流れ。できるだけ今あるカテゴリーを使い、合うものが無いときだけ新しく作る）。

```md
topic: 実況動画づくり
topicSlug: video-making
```

- 書いていない記事は、イラスト紹介（`category: illustration`）なら「イラスト紹介」（`illustration`）、それ以外は「開発の話」と出す（カテゴリーのページは無い）
- `category`（`dev` / `illustration`）は記事の種類として今までどおり残す
- 当てたときの画面を、本物の記事を書き換えずに撮る: `node scripts/preview-topics.mjs <カテゴリーの JSON> <出力フォルダ> [--tmp <一時フォルダの親>]`
  （JSON は `{ "<記事の slug>": { "topic": "...", "topicSlug": "..." } }`。サイトを一時フォルダに写して当て、ビルドし、Chrome のヘッドレスで
  記事の一覧・カテゴリーのページ・記事のページ・部屋のトップをパソコン幅（1280）とスマホ幅（390）で撮る）

#### 記事の分類

frontmatter の `category` が `dev`（開発の話。既定）か `illustration`（イラスト紹介）。部屋の記事一覧で分類ごとに見られる（`/suzuha/articles/category/<分類>/`）。
イラスト紹介の記事は `image`・`imageAlt`・`gallery`（ギャラリーの絵の名前）を持ち、記事の冒頭に絵と「ギャラリーで見る」を出す（「AI で作った絵です」の表記は付けない）。ギャラリーの絵からは `article` で紹介記事へつなぐ。

#### 絵を飾る

`src/content/gallery/<id>.json` と `public/suzuha/gallery/<id>.webp`・`<id>-thumb.webp` の組で 1 枚。

```json
{ "date": "2026-10-10", "comment": "涼葉の一言", "alt": "絵の説明",
  "image": "/suzuha/gallery/<id>.webp", "thumb": "/suzuha/gallery/<id>-thumb.webp",
  "width": 1200, "height": 1600 }
```

普段は sns-marketing の確認画面で**イラスト紹介の記事**を承認すると、記事と一緒に、画像の中の情報（生成のプロンプト・設定・撮影や作成の情報）を
すべて消して Web 用（webp）に変換し、ここに書き込んでコミットする（承認が公開の合図で、push と公開の確かめまで自動で進む）。**手で置くときも、画像の情報を消してから置く。**

絵を足すいちばん手軽な道は、涼葉の管制室（sns-marketing・127.0.0.1:4823/suzuha）の「絵を飾る」に絵を入れて送ること（2026-10-17）。
涼葉が紹介の記事を書いて承認待ちに入れ、承認すると記事と一緒にここへ書き込まれる。

### 将来 Games を足すとき

`kind: 'game'` を付けたアプリは `releasedApps()`（= `kind: 'app'` のみ）から外れるので、
`apps.ts` に `releasedGames()` を足して Games セクションを作れば、アプリの一覧を壊さずに
分類を増やせる。今は全件 `kind` 未指定＝`'app'` 扱い。

### トップページ

設定は `src/data/home.ts` だけ。絵はアプリの専用 HP の入口の絵をそのまま使うので、向こうを直せばここも変わる。

- `scenes`: 入口（`components/Stage.astro`）で切り替わる場面の色と、何のアプリかの一言。並び順がアイコンの並び順。一言はアプリの一覧にも出る
- `picks`: いちばん上に大きく並べる「今いち押しの作品」（`components/Picks.astro`。2026-12-31 所長: ボドゲ横丁とデータ雀）。ここに入れたものは、下の切り替わる入口には出さない
- `ownSites`: 公式サイトを別に持つアプリ（今はボドゲ横丁。2026-12-31 所長）。SULab の中にページを作らず、そのサイトへつなぐ。絵は `public/apps/<slug>/site/` の hero.webp・hero-tall.webp と `public/apps/<slug>.png` だけ要る。開店したら一言の「（開店準備中）」を外す
- `groups`: 使いみちごとの分け方。入れ忘れたアプリは「そのほか」に出る
- 場面は 6.5 秒ごとに切り替わる。アイコンを押すか「止める」で止まり、動きを減らす設定の人には自動で切り替えない
- トップは情報を増やしすぎない（2026-12-27 運営者）。絵は入口だけ、一覧はアイコン・名前・一言だけ。要望フォームは `/request/`
- お知らせは `src/data/notices.ts` の先頭に足す。全部は `/news/`、トップにはアプリごとに新しい 1 件ずつ、5 件まで出る。アプリをストアに出したら、ここにも足す
- 共有カード（`og.jpg`）に並べるアプリは `scripts/generate-assets.mjs` の `cardApps`。変えたら `npm run assets`

### App Store のリンクを設定する

該当アプリの `appStoreUrl` に実際の URL を入れる。空文字のあいだは App Store ボタンが
出ず、詳細ページに「準備中です」と表示される。

### Google Play のリンクを設定する

該当アプリの `googlePlayUrl` に URL を入れると、App Store のボタンの代わりに、App Store と Google Play の公式バッジが並ぶ
（`src/components/StoreBadges.astro`・画像は `public/brand/badges/`。広告のリンク先のページと共用）。
あわせて `platforms` に 'Android' を足し、`notice` のテスター募集を消す。バッジの色や形は変えない。

### X アカウント・問い合わせ先を設定する

`src/data/site.ts` の `xHandle`（@ なし）と `contactEmail` を埋める。空のあいだは
ヘッダー・フッター・X セクションのリンクが自動的に非表示になる。

### アイコン・スクリーンショット

- アイコン: `public/apps/<slug>.png`（256×256 に縮小済み）
- スクリーンショット: `public/apps/<slug>/01.webp`〜。現在の画像は各アプリの
  App Store 掲載スクリーンショット（最大4枚・幅600pxのWebP）を取り込んだもの。
  差し替えるときは同じパスに置き、`screenshots` の `{ src, alt }` を合わせる。
  詳細ページ（専用 HP がまだ無いアプリ）のヒーローは1枚目、
  Screenshots セクションは全枚数を表示する。未設定なら
  アイコンを使ったプレースホルダーになる。

## ブランドアイコン

`brand/avatar-master.png`（X アカウントと同じ正方形トリミング）がマスター。
差し替えて `npm run assets` を実行すると、以下がまとめて再生成される。

- `public/og.jpg` … トップの共有カード（名前とアプリの入口の絵 6 枚）
- `public/apple-touch-icon.png` / `public/favicon.png`
- `public/brand/avatar.webp` … ヘッダーと「SULab について」で使う軽量版

マスターは `public/` の外に置いてあるので、重い元画像は公開されない。

## テーマ（ライト / ダーク）

**2026-12-27 の改装からライトテーマ**（それまではダーク）。配色は `src/styles/theme-dark.css` と
`src/styles/theme-light.css` にトークンとして分けてあり、切り替えは
`src/styles/global.css` の先頭1行だけ。

```css
@import './theme-light.css';  /* 前の黒い見た目に戻すなら './theme-dark.css' */
```

ダークに戻す場合は `src/layouts/Base.astro` の `theme-color`（`#fbfbfd`）も
`#0a0b0e` に変える。個別の色はコンポーネントに直接書かず、必ずテーマ側のトークン
（`--surface` / `--line` / `--text-muted` / `--tint-strong` など）を使うこと。
アプリごとのアクセント（`--app-accent`）から派生する色も `--accent-text` などの
トークン経由なので、テーマを変えても明るさが自動で合う。

## 共有したときのカード（OGP）

X などにリンクを貼ったときの画像は、アプリごとに別にしてある（1200×630）。
データ雀は `public/apps/data-jong/site/card.png`（広告のリンク先のページと共用）、ほかは `public/apps/<slug>/card.jpg`（専用の HP の入口の絵に名前と一言を載せる）、それ以外のページは共通の `public/og.jpg`。
アプリを足したり、名前・一言・アイコン・入口の絵を変えたりしたら `python3 scripts/generate-cards.py` を実行する
（データ雀も作り直すときは、引数に `~/mahjong-score-expo/marketing/play-store/raw` を渡す）。

## アクセス計測（自分の閲覧は必ず除外する）

`src/layouts/Base.astro` 末尾のスクリプトが、ページ閲覧・クリックを Cloudflare Worker
（`sudev-site-analytics`、管制室の「HP閲覧数」に表示）へ送っている。

- **すーさんが普段使うブラウザでは、最初に1回だけ `?meonly=1` を付けて開けばよい。**
  例: `https://suaiillust-eng.github.io/sudev-site/?meonly=1`
  一度開くとそのブラウザに `localStorage: su-owner=1` が付き、以降そのブラウザからの
  アクセスは（パラメータなしでも）自動で計測対象から外れ続ける。ブラウザ・端末を
  変えた場合や、サイトデータを消した場合は、その環境でもう一度だけ開き直す。
- **Claude（Claude in Chrome でのブラウザ操作）はこの限りではない。** セッションご
  とに新しいプロファイルで始まりフラグが引き継がれないため、Claude が本番HPを開い
  て確認する作業をするときは毎回 `?meonly=1` を付け直すこと（Claude自身への注意）。
- **ローカル（`npm run dev` / `npm run preview`）は計測されない**（`localhost` /
  `127.0.0.1` はスクリプト側で自動除外済み）。
- 計測データをリセットしたい場合は `~/sudev-site-analytics` の KV（namespace id
  `e805451691844e119ddd13f3fa5f16d0`）から `pv:*` / `siteday:*` / `sitetotal` の
  キーを削除する（`req:*` は「ご要望」データなので消さないこと）。管制室側の
  `stats/hp` ドキュメントも合わせて更新が必要。

## データ雀の専用 HP

`/apps/data-jong/` は、ほかのアプリの専用 HP の骨組み（下）も使わない、単独で作った HP（`src/pages/apps/data-jong.astro`・`src/styles/data-jong.css`）。
サイトのヘッダーとフッターは出さず、`Base.astro` の `solo` でタブのアイコンやタイトルもデータ雀のものにしている。

- 機能・データの一覧・無料とプレミアムのちがい・質問は、`data-jong.astro` の上のほうの一覧を直す（`apps.ts` の `features` は使わない）
- データ雀の X（@datajan_app）は、`data-jong.astro` の `xHandle` に @ なしで入れてある（空にすると出ない）
- 「SULab の麻雀アプリ」は `mahjong` の並び。それ以外のアプリは下に小さく出る
- 画像と動画は `public/apps/data-jong/site/`（作り直しは `~/mahjong-score-expo/marketing/site-art/build.sh`）。画面は見本の名前と成績だけを使い、ポイントの合計や「収支」は写さない

## アプリの専用 HP（データ雀以外の 11 本）

どのアプリも `src/pages/apps/<slug>.astro` が専用の HP。骨組みは共通の `src/components/AppSite.astro`、形とアプリごとの色・書体は
`src/styles/app-site.css`（`body.as-<slug>`）。

- できること・使い方・無料と有料のちがい・質問は、各ページの上のほうの一覧を直す（`apps.ts` の `description`・`features` は使わない。名前・一言・ストアのリンクは `apps.ts` から）
- 「触って試せる」所は各ページの中にある。語源・ボードゲーム・旅跡のコレクションの一覧は `src/data/app-sites/`（アプリのデータから取り出したもの。アプリ側が変わったら合わせる）
- 専用のページがまだ無いアプリは、今までどおり `[slug].astro` の共通のページになる
- 入口の絵は 3 通り。直したら最後に `assets.py` と `generate-cards.py` を実行する
  - 写真（マイめし・旅跡・BodoLink・うちの子図鑑・AIlluNote）: フリー写真にアプリの画面を重ねる（`compose.py`。出どころは `scripts/site-art/photos/README.md`）
  - 画面だけ（LexLinka・設定判別・Cost Timeline）: アプリの画面を 3 枚並べる（`compose.py`）
  - 3D（コンボ計算・卓見・雀リーグ）: Blender で描く（`build.sh`・`scenes.py`。`~/MahjongReader` などの牌の絵も読む）

- 卓見は横画面のアプリなので、章に `land: '<後ろに敷く絵>'` を付けて、横向きのスマホの枠で見せる。画面（`public/apps/takken/site/s-*.webp`・1600×736）は、
  広告と課金を外したアプリの写しに見本の一局を入れ、iPhone 17 のシミュレーターで撮ったもの（2026-12-27。ストアの画像は小さくて使えない）

```bash
python3 scripts/site-art/screens.py <画面の置き場>      # ストアの画像からスマホの画面を切り出す
python3 scripts/site-art/compose.py <画面の置き場>      # 写真と画面の絵を組み立てる（数秒）
bash scripts/site-art/build.sh <画面の置き場> [slug ...] # 麻雀の 3 本を描く（数分）
python3 scripts/site-art/assets.py <画面の置き場>       # public/apps/<slug>/site/ に入れる
python3 scripts/generate-cards.py                      # 共有のカードを作り直す
```

## 広告のリンク先（端末で振り分けるページ）

`public/go/data-jong/x-a/`・`x-b/` は、データ雀の X 広告（パターン A・B）のリンク先。iPhone は App Store、Android は Google Play へすぐ移し、
パソコンなどでは両方のバッジを出す。どこからもリンクせず、検索にも出さない（noindex）。`IOS_URL` は App Store Connect で作った
キャンペーンリンク（`x_ad_a`・`x_ad_b`）。下書きと数字の見方は `~/mahjong-score-expo/marketing/ads-prep/`。

## ご要望（要望フォーム）の受信

HP の要望フォームと、アプリ内の要望フォーム（旅跡など）は、どちらも `sudev-site-analytics` の
`POST /request` に `{ app, message }` を送る。受信した要望は KV の `req:*` に入る。

- 一覧 `GET /requests` と削除 `DELETE /requests/<id>` は **`Authorization: Bearer <SYNC_TOKEN>`
  の見出しが必須**（2026-09-24 から。誰でも読めて消せる状態だったため）。管制室の「ご要望」へ
  同期するときも、この見出しを付けて送ること。
- 2026-11-12 から、URL の `?token=<SYNC_TOKEN>` で渡す形は受け付けない（URL は記録に残るため）。
  `POST /app-downloads/sync`・`POST /app-stats/sync`・`GET /debug/explore-app` も同じく見出しで渡す。
- 例: `curl -H "Authorization: Bearer $SYNC_TOKEN" https://sudev-site-analytics.tabiato.workers.dev/requests`
- Worker のコードは GitHub の非公開の置き場 `suaiillust-eng/sudev-site-analytics` にある。

## 公開（GitHub Pages）

1. GitHub に新しいリポジトリを作り、この中身を push する
2. リポジトリの Settings → Pages → Source を **GitHub Actions** にする
3. `main` に push すると `.github/workflows/deploy.yml` がビルドして公開する

`https://<user>.github.io/<repo>/` のようなプロジェクトページでも、ワークフローが
`BASE_PATH` を渡すのでリンク・画像のパスは自動で合う。独自ドメインを使う場合は
`src/data/site.ts` の `url` と `astro.config.mjs` の `site` をそのドメインに変更する。

## 構成

```
src/
  data/apps.ts      アプリ情報（ここだけ触れば増減できる）
  data/home.ts      トップの場面の色と一言・使いみちの分け方
  data/site.ts      サイト名・X・問い合わせ先
  pages/index.astro トップページ
  pages/apps/<slug>.astro  アプリの専用 HP（骨組みは components/AppSite.astro）
  pages/apps/[slug].astro  専用 HP がまだ無いアプリの詳細ページ（自動生成）
  pages/articles/          記事の一覧と個別ページ（content/articles/*.md から自動生成）
  content/articles/        記事の Markdown
  content.config.ts        記事の frontmatter の形
  data/authors.ts          記事の書き手（涼葉）と全記事に出す一文
  pages/contact.astro, privacy.astro, 404.astro
  components/       Header / Footer / Stage（トップの入口）/ NoticeBoard / AppCard / AppStoreButton
scripts/generate-assets.mjs  OGP・favicon 生成
```
