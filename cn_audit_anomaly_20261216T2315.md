# CN audit 2026-12-16 23:15–23:25 JST (cn_scan_20261216T2315_audit.json)

files 53085 / strict 6 / rare(non-JIS) 535 / fffd 379 / hits_files 240。
22:28 scan（34251/strict6/rare339）比: 対象 +18834（works 9127・entities 5744・topics 429 の未追跡新層をスキャン包含）、strict 増分 0、rare +196（works/ 鏡像によるグリフ二重計上）。

## 計測経過（tree が chain 再編中で変動、2 回スキャン）
- 23:15 中間スキャン: 49550/strict11 = baseline 系 + works/ 鏡像 质x2・纪x1・類x1 + **新規 full/YJ-T055/p1.md:1576 U+53D8 变**（本文«…变化して見守ってきた…»）。
- 23:2x 確定スキャン: 53085/strict6 = 22:28 baseline と同一集合。**变 は full/ 再ビルドで消滅**（v145 以降の emit 側 cn_gate strict ゲート有効、質鏡像 2 件も同様に消滅）。变 は transient leak として解決確認、追加対処不要。

## strict 内訳（現況）
- baseline 許容 3: 𠀋 full/YJ-T076/p3・類 full/YJ-T169/p1・類 old/works/無題_言理の妖精語りて曰く_2.md（原文逐語 mojibake）
- 逐語 1: old/works/中華的鉄人.md «GOYURA派醤妹以纪中华料理…»（中国語原文逐語・適法、旧来推奨=「」囲い化は未実施）
- **未修復リーク 2（21:45 報告から継続・chain 側再提出）**: old/works/オルガンローデの記述.md:18 质→質 / old/works/紀神の性質.md:18 性质→性質。源台帳 L1/runs/20261120T0902_l1works・L1/runs/20261122T0533_l1works の works/*:17 側も未正規化のまま。CN2JP に 质→質・变→変 あり、body 行込み正規化で解消可。

## jobs
- Strata /health ok（swift-1.5-iq3_xxs loaded・strata.exe 稼働 85GB）。
- Allusionist 側 chain_v148/v149 running（起動 ~12分/9分・awiki2 processes.json）、work commit+push job running。
- Yuragi chain 進行中（HEAD 22:34 audit・subjects fix 22:10・works/ 書込 23:07・M 数 23:15=2984→23:2x=1839 と収束進行）。停滞なし。

## git
- site HEAD 251afa226 = origin/main（sync 0/0）。
- dirty: M 1839 + D 1 + 未追跡 5（content/works 9127・content/entities 5744・content/topics 429 新層）。内訳: authors ~2960 件は frontmatter CRLF 混入（normalize_lf 対象・収束中）、実質 diff 219 件（full/ T179 系 body 再ビルド・widx 索引 1738/1738 入替）。chain v141 qbuild 収束過渡。
- **chain 側アクション要**: (a) commit 前に normalize_lf 再走（authors CRLF クリーンのコミット同梱）、(b) works/entities/topics 新層の commit 取り込み、(c) 源台帳 works/*:17 の 质 正規化。次監査でコミット反映を確認。
