/**
 * お知らせ。/news/ に全部、トップには latest() の分だけ出る。
 * 新しい方が上（配列の先頭）に来るように追加していく。日付はストアで公開された日（日本時間）。
 */
export interface Notice {
  date: string; // YYYY-MM-DD
  title: string;
  body?: string;
  /** src/data/apps.ts の slug。アイコンを添えて、そのアプリのページへつなぐ */
  appSlug?: string;
}

export const notices: Notice[] = [
  { date: '2026-12-27', title: '公式サイトを新しくしました',
    body: 'アプリごとの専用ページも、すべて新しくなりました。' },
  { date: '2026-12-25', appSlug: 'data-jong', title: 'データ雀の Android 版を公開',
    body: 'Google Play からダウンロードできるようになりました。' },
  { date: '2026-12-24', appSlug: 'data-jong', title: 'データ雀の日付のまとまりを改善',
    body: '日付をまたいで遊んだ日も、記録が1日にまとまるようになりました。' },
  { date: '2026-12-08', appSlug: 'data-jong', title: 'データ雀の対局中の全画面広告を廃止',
    body: '対局の途中で、画面全体に広告が流れなくなりました。' },
  { date: '2026-11-30', appSlug: 'data-jong', title: 'データ雀にウマオカ統一表示を追加',
    body: 'ウマ・オカが違う対局も、同じ条件にそろえて見比べられます。使い方を案内するチュートリアルも付きました。' },
  { date: '2026-10-15', appSlug: 'tomoshibi', title: '新作「ともしびの森」を公開',
    body: 'ランタンの灯りで夜を越える、縦画面のローグライトです。' },
  { date: '2026-10-12', appSlug: 'data-jong', title: 'データ雀にシーズン分けを追加',
    body: '記録を「シーズン1」「シーズン2」と分けて残せるようになりました。' },
  { date: '2026-10-03', appSlug: 'mahjong-league', title: '雀リーグの共有グループを改善',
    body: '共有グループに参加できないことがある不具合を直しました。自分だけのグループは、いくつでも無料で作れます。' },
  { date: '2026-09-25', appSlug: 'tabiato', title: '旅跡に共有機能を追加',
    body: '訪れた場所の記録を、家族や友達と地図で共有できるようになりました。' },
  { date: '2026-09-23', title: 'ブランド名を SULab に変更',
    body: 'アプリ開発に加えて、動画制作などAIを使った活動全般を行っていきます。' },
  { date: '2026-09-23', title: 'AI動画コンテンツの制作を準備中',
    body: 'YouTube での発信を予定しています。詳細は追ってお知らせします。' },
  { date: '2026-09-10', appSlug: 'uchinokozukan', title: 'うちの子図鑑の写真の不具合を修正',
    body: '写真のアップロードの不具合を直しました。動画の追加は終了し、写真専用になりました。' },
  { date: '2026-09-07', appSlug: 'mahjong-league', title: '「雀リーグ」を公開' },
  { date: '2026-09-04', appSlug: 'lexlinka', title: '「LexLinka」を公開' },
  { date: '2026-07-24', appSlug: 'bodolink', title: '「BodoLink」を公開' },
  { date: '2026-07-17', appSlug: 'combo-keisan', title: '「コンボ計算」を公開' },
  { date: '2026-07-17', appSlug: 'takken', title: '卓見にボタンの説明を追加',
    body: '盤面の左側にあるボタンの説明を、いつでも見られるようになりました。' },
  { date: '2026-07-07', appSlug: 'my-meshi', title: 'マイめしの地図の操作を改善',
    body: 'タップした場所へピンを動かせるようになりました。' },
  { date: '2026-07-01', appSlug: 'cost-timeline', title: '「Cost Timeline」を公開' },
  { date: '2026-06-25', appSlug: 'setting-tool', title: '「設定判別ツール My Brain」を公開' },
  { date: '2026-06-21', appSlug: 'my-meshi', title: '「マイめし」を公開' },
  { date: '2026-06-16', appSlug: 'tabiato', title: '「旅跡」を公開' },
  { date: '2026-06-12', appSlug: 'takken', title: '「卓見」を公開' },
  { date: '2026-05-30', appSlug: 'uchinokozukan', title: '「うちの子図鑑」を公開' },
  { date: '2026-05-15', appSlug: 'aillunote', title: '「AIlluNote」を公開' },
  { date: '2026-05-10', appSlug: 'data-jong', title: '「データ雀」を公開' },
];

/** トップに出す分。同じアプリばかり並ばないよう、アプリごとに新しい 1 件だけ */
export const latest = (n = 5) =>
  notices.filter((a, i) => !a.appSlug || notices.findIndex((b) => b.appSlug === a.appSlug) === i).slice(0, n);
