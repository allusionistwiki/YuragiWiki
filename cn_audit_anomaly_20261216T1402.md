# CN audit anomaly 2026-12-16 14:03 JST (cn_scan_20261216T1402_audit.json)

files 49550 / strict 7 (baseline 2) / rare 325。

## 生成侧 CN 混入（要修復・chain 側へ再提出）
- works/オルガンローデの記述.md:21 掲載文脈 «…で構成する物质…» → 质→質
- works/紀神の性質.md:21 掲載文脈 «…紀神の武力神的性质…» → 性质→性質
both = L1 works 掲載文脈（生成文）への簡体字 质 リーク。publish emit の cn_gate strict ゲート通過後に置換、台帳 run 側原文も確認要。

## 原文逐語（許容・baseline 準拠）
- 𠀋 full/YJ-T076/p3、類 full/YJ-T169/p1（baseline 既知 mojibake）
- 類 works/無題_言理の妖精語りて曰く_2.md:21618（T169 逐語引用）
- 变 full/YJ-T055/p1:996（小説原文逐語）
- 纪 works/中華的鉄人.md:21 = 中国語原文逐語引用 «GOYURA派醤妹以纪中华料理克制きゆら，ム・ムー制闇锅»。→ 引用記号「」で囲われず 掲載文脈行に素出しされているため scan 上 strict 計上。スタイル是正（「」化）推奨、内容的には逐語で適法。

## git 状態
- site HEAD 09c4fb9ff (audit 13:31) main=origin、3102 dirty = v136 publish 進行中（14:02:35 ログ書込み確認、正常トランジェント）。cn_scan_20261216T1402_audit.json + cn_scan_latest.json は site ツリー配置済み・chain の SITE_COMMIT に同載予定（audit 側で途中コミットFILES を巻き込まないため本 run では commit せず）。
- work HEAD e9a02ee51 (13:52) main=origin clean。
- jobs: Strata 正常（auth-required 応答）、v136 稼働中・v137 キュー待ち・v135 leaf_gate ABORT は work 側 converge t36 で解消済み。停滞なし。

## 解消確認 2026-12-16 14:39 JST（cn_scan_20261216T1438_audit.json）
files 34251 / strict 2（baseline 𠀋・類 のみ）/ rare 129。works ツリー供給が site から降ろされ
质/性质/纪 リーク 3 件すべて消滅。生成側 CN 混入ゼロ。CI 直近 6 run 全 success（HEAD 09c4fb9ff 含む、
v119 の CI failure 49466722058 は 12-15 付の旧事象）。
