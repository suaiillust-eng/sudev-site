/**
 * トップページだけで使う設定。アプリの名前や説明は apps.ts。
 * 新しいアプリは、scenes に色と一言（何のアプリか）を足し、groups のどれかに slug を入れる（入れ忘れると「そのほか」に出る）。
 */
import { releasedApps, type App } from './apps';

/** 入口で切り替わる場面。絵は public/apps/<slug>/site/hero.webp と hero-tall.webp（アプリの専用 HP と同じ） */
export interface Scene {
  /** 何のアプリかを、短く */
  stamp: string;
  /** 文字の下に敷く色（R G B）と濃さ */
  scrim: string;
  sa: number;
  /** 文字の色 */
  fg: string;
  /** この場面のときの、ページ上側の淡い地の色 */
  tint: string;
}

/** 並び順が、そのまま入口のアイコンの並び順になる */
export const scenes: Record<string, Scene> = {
  'data-jong': { stamp: 'リアル麻雀の成績記録', scrim: '4 22 13', sa: 0.86, fg: '#fff', tint: '#d5ebdd' },
  'tomoshibi': { stamp: 'ランタンのローグライト', scrim: '7 7 15', sa: 0.6, fg: '#fff', tint: '#f3e4cd' },
  'my-meshi': { stamp: '自分専用のグルメ記録', scrim: '255 248 238', sa: 0.6, fg: '#4a2a17', tint: '#fff3e4' },
  'lexlinka': { stamp: '部品で覚える英単語', scrim: '10 15 50', sa: 0.7, fg: '#fff', tint: '#dfe3ff' },
  'bodolink': { stamp: 'ボードゲーム会のアプリ', scrim: '242 234 218', sa: 0.6, fg: '#222b4a', tint: '#f3ead8' },
  'tabiato': { stamp: '旅の記録アプリ', scrim: '12 44 74', sa: 0.6, fg: '#fff', tint: '#d8e8f4' },
  'combo-keisan': { stamp: '麻雀の検討アプリ', scrim: '5 28 19', sa: 0.6, fg: '#fff', tint: '#d9ebe1' },
  'setting-tool': { stamp: 'パチスロの設定推測', scrim: '3 5 16', sa: 0.6, fg: '#fff', tint: '#d9e3ff' },
  'takken': { stamp: '麻雀の「読み」の練習', scrim: '14 44 16', sa: 0.66, fg: '#fff', tint: '#dcebd9' },
  'mahjong-league': { stamp: '仲間内の麻雀リーグに', scrim: '88 16 18', sa: 0.62, fg: '#fff', tint: '#f7deda' },
  'uchinokozukan': { stamp: 'ペットと子供のアルバム', scrim: '22 14 7', sa: 0.62, fg: '#fff', tint: '#f3e5d2' },
  'cost-timeline': { stamp: 'サブスクと固定費の管理', scrim: '205 212 246', sa: 0.7, fg: '#1f2650', tint: '#e3e8fd' },
  'aillunote': { stamp: 'AIイラストのプロンプト帳', scrim: '4 4 7', sa: 0.5, fg: '#fff', tint: '#e7dcfb' },
};

const groups = [
  { title: '麻雀を打つ人に', slugs: ['data-jong', 'mahjong-league', 'combo-keisan', 'takken'] },
  { title: '思い出を残す', slugs: ['my-meshi', 'tabiato', 'uchinokozukan'] },
  { title: '集まる、遊ぶ', slugs: ['tomoshibi', 'bodolink', 'setting-tool'] },
  { title: '学ぶ、つくる、やりくりする', slugs: ['lexlinka', 'aillunote', 'cost-timeline'] },
];

export const sceneApps = () => {
  const released = releasedApps();
  return Object.keys(scenes)
    .map((slug) => released.find((a) => a.slug === slug))
    .filter((a): a is App => Boolean(a))
    .map((app) => ({ app, scene: scenes[app.slug] }));
};

export const appGroups = () => {
  const released = releasedApps();
  const rest = released.filter((a) => !groups.some((g) => g.slugs.includes(a.slug)));
  return [
    ...groups.map((g) => ({ title: g.title, apps: g.slugs.map((s) => released.find((a) => a.slug === s)).filter((a): a is App => Boolean(a)) })),
    { title: 'そのほか', apps: rest },
  ].filter((g) => g.apps.length > 0);
};
