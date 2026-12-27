/**
 * OGP 画像・favicon・apple-touch-icon を生成する。
 * 実行: npm run assets
 *
 * 元になるのは brand/avatar-master.png（X アカウントと同じ正方形トリミングのアイコン。
 * 配信はしないマスター画像）。アイコンを変えるときはこれを差し替えて再実行する。
 * ページ表示用の public/brand/avatar.webp も合わせて生成される。
 * og.jpg にはアプリの入口の絵も並ぶので、絵を変えたときも再実行する。
 */
import sharp from 'sharp';
import { statSync } from 'node:fs';

const OUT = 'public';
const AVATAR = 'brand/avatar-master.png';
const W = 1200;
const H = 630;

/** 共有カード（og.jpg）に並べるアプリ */
const cardApps = ['data-jong', 'my-meshi', 'tabiato', 'uchinokozukan', 'bodolink', 'cost-timeline'];

/** 正方形画像を円形に切り抜く */
async function circle(src, size) {
  const mask = Buffer.from(
    `<svg width="${size}" height="${size}"><circle cx="${size / 2}" cy="${size / 2}" r="${size / 2}"/></svg>`,
  );
  return sharp(src)
    .resize(size, size, { fit: 'cover' })
    .composite([{ input: mask, blend: 'dest-in' }])
    .png()
    .toBuffer();
}

/** 角丸（iOS 風スクイーカル相当の単純な角丸）に切り抜く */
async function rounded(src, size, radiusRatio = 0.23, height = size) {
  const r = Math.round(size * radiusRatio);
  const mask = Buffer.from(
    `<svg width="${size}" height="${height}"><rect width="${size}" height="${height}" rx="${r}" ry="${r}"/></svg>`,
  );
  return sharp(src)
    .resize(size, height, { fit: 'cover' })
    .composite([{ input: mask, blend: 'dest-in' }])
    .png()
    .toBuffer();
}

// ---- OGP ----------------------------------------------------------------
// 左に名前と一言、右にアプリの入口の絵を 6 枚並べる
const bg = `
<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}">
  <defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d5ebdd"/><stop offset="1" stop-color="#fbfbfd"/></linearGradient></defs>
  <rect width="${W}" height="${H}" fill="url(#g)"/>
  <text x="60" y="330" font-family="Hiragino Sans" font-size="88" font-weight="800" fill="#151a21" letter-spacing="-2">SULab</text>
  <text x="64" y="398" font-family="Hiragino Sans" font-size="29" font-weight="700" fill="#151a21">日々使うものを、</text>
  <text x="64" y="442" font-family="Hiragino Sans" font-size="29" font-weight="700" fill="#151a21">自分が欲しい形で。</text>
</svg>`;

const [TW, TH, GAP] = [330, 190, 16];
const composites = [{ input: await circle(AVATAR, 120), left: 60, top: 96 }];
for (const [i, slug] of cardApps.entries()) {
  const src = await sharp(`${OUT}/apps/${slug}/site/hero.webp`).resize(TW, TH, { fit: 'cover', position: 'right' }).png().toBuffer();
  composites.push({ input: await rounded(src, TW, 18 / TW, TH), left: 462 + (i % 2) * (TW + GAP), top: 14 + Math.floor(i / 2) * (TH + GAP) });
}

await sharp(Buffer.from(bg)).composite(composites).jpeg({ quality: 88, mozjpeg: true }).toFile(`${OUT}/og.jpg`);

// ---- favicon / apple-touch-icon ----------------------------------------
await sharp(await rounded(AVATAR, 180, 0.22)).toFile(`${OUT}/apple-touch-icon.png`);
await sharp(await circle(AVATAR, 64)).toFile(`${OUT}/favicon.png`);

// ページ内で使う軽量版（ヘッダー・X セクション）
await sharp(AVATAR).resize(256, 256, { fit: 'cover' }).webp({ quality: 86 }).toFile(`${OUT}/brand/avatar.webp`);

const kb = (p) => Math.round(statSync(p).size / 1024) + 'KB';
console.log(
  `generated: og.jpg (${kb(`${OUT}/og.jpg`)}), apple-touch-icon.png (${kb(`${OUT}/apple-touch-icon.png`)}), favicon.png (${kb(`${OUT}/favicon.png`)}), brand/avatar.webp (${kb(`${OUT}/brand/avatar.webp`)})`,
);
