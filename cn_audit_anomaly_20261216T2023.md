# CN audit 2026-12-16 20:23 JST (cn_scan_20261216T2023_audit.json)

files 34251 / strict 6（baseline 2 + 新規 4）/ rare 325 / hits_files 190。
19:51 scan（strict 2・rare 129）比で works 供給ツリー再出版に伴うリーク再発。

## 生成侧 CN 混入（要修復・chain 側へ再提出）
- old/works/オルガンローデの記述.md:18 «…で構成する物质…» → 质→質
- old/works/紀神の性質.md:18 «…紀神の武力神的性质…» → 性质→性質
  源台帳: L1 runs 20261120T0902_l1works・20261122T0533_l1works 各 works 同 2 件 :17 に同一リーク。
  ヘッダ «類型» は v145 の 类型→類型 正規化で正規済、body 掲載文脈の 质 系が未ゲート。
- old/works/中華的鉄人.md:18 «GOYURA派醤妹以纪中华料理克制きゆら，ム・ムー制闇锅» = 中国語原文逐語（適法）。
  「」囲いなしで掲載文脈に素出し → scan 上 strict/rare 計上（别处华锅纤压 含む rare 増分はこの行由来）。スタイル是正（「」化）推奨。
- v140 chain の CN_GATE は work 供給側のみ検査（bad: 0）。site publish の works ピッカー（normkey 品質スコア）が汚染 run 版を old/works に復活させた経路。
  対策案: 当該 2 run 2 件の body 正規化（质→質・性质→性質）+ publish emit 側 cn_gate strict ゲート（body 行込み）。

## baseline 準拠（許容）
- 𠀋 full/YJ-T076/p3・類 full/YJ-T169/p1（原文逐語 mojibake）+ 無題_言理の妖精語りて曰く_2.md:類（T169 逐語引用）。

## jobs / git
- Strata 正常（/health status=ok）。chain v140 20:05 起動・SITE_PUSH 20:16 SITE_SHA 1aba9d3dd・WORK_PUSH_EXIT 0・CIWATCH_RUN 49783870859。v141 lane 1 読解進行中（progress 60/100・FAIL 10/60 = 監査 sheet ゲート棄却、停滞なし）。
- site HEAD 1aba9d3dd main=origin sync 0/0 clean（本 scan 2 ファイル + 本 note を本 commit で載せる）。
- work HEAD 8d6b12ece main=origin・dirty 1 = audit_v32_read_1.json（v141 lane 進行中ファイル、正常トランジェント・lane 側コミットに委ねる）。
