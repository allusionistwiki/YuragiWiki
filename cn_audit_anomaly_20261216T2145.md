# CN audit 2026-12-16 21:40 JST (cn_scan_20261216T2140_audit.json)

files 34251 / strict 6 / rare(non-JIS) 339 / hits_files 197 / U+FFFD 183。
20:23 scan（strict 6・rare 325・hits_files 190）比で strict 増分 0、rare +14（old/works 再出版由来）。

## strict 内訳
- baseline 許容 3: 𠀋 full/YJ-T076/p3・類 full/YJ-T169/p1（原文逐語 mojibake）・類 old/works/無題_言理の妖精語りて曰く_2.md（T169 逐語引用）
- 逐語 1: old/works/中華的鉄人.md «GOYURA派醤妹以纪中华料理…»（中国語原文逐語・適法）→ 「」囲い化(style)推奨
- **未修復リーク 2（20:23 報告から継続・chain 側再提出）**:
  - old/works/オルガンローデの記述.md:18 «…で構成する物质…» → 质→質
  - old/works/紀神の性質.md:18 «…紀神の武力神的性质…» → 性质→性質
  - 源台帳側も未正規化（実測 2026-12-16 21:44）: L1/runs/20261120T0902_l1works/works/*:17・L1/runs/20261122T0533_l1works/works/*:17 に同一リーク。
  - 対策: 上記 2 run 2 件の body 正規化（质→質・性质→性質）+ publish emit 側 cn_gate strict ゲート（body 行込み）。v145 publish 後も site に残存確認済。

## jobs
- Strata /health status=ok（swift-1.5-iq3_xxs loaded・GPU 23.9/24.5GB・util 0% = I/O 律速バースト型正常）。
- chain v145 完走（site push 15e214cc 21:16・CI run 49794365635 **success 21:45:21**）。
- **異常: publish 連鎖 2 本並走**。chain_v142_lf.sh（watch_v146 が 20:49:34 REVIVE・RUNID=20261216T1640_l1det）と chain_v146_lf.sh（20:47:45 起動・RUNID=20261216T2055_l1det2）が v142.lock 除去挟雑で双方進行し、21:36〜 qbuild 2 本（node 28472 / 25112）が同一 qi-build 出力・同一 chain_v142.out へ並記（21:36 ゲートログにInterleaved 乱れ実測）。latest.txt 最終値 = 20261216T2055_l1det2（21:34・v146 側）。
  → 推奨: v131b 前例準用で REVIVE 側 v142 ツリー（bash 27088/24324・node 28472）を殺し v146 単一系統に収束、site/work push は v146 の gate 通過分に限定。
- v32 主題監査: lane1 DONE ok73/major10・lane2 DONE ok72/major7・lane3 80/100 進行（FAIL 行はグローバル item 採番のゲート棄却、停滞なし）。
- cron 稼働正常（ledger tick 20:55/21:35・cron last_run 21:18/21:32/21:42、delivery error なし）。

## git
- site HEAD 15e214cc = origin/main（sync 0/0）。dirty 1 = content/subjects/眼鏡.md（2055_l1det2 供給差替＋BBS マーカー `-->` 除去・chain Transient、chain commit 任せ）。
- work HEAD 95a9c6526 = origin/main（sync 0/0）。dirty 3 = gate_ledger.json（tick 21:34）/ newwiki/subject_pages/latest.txt（2055_l1det2）/ system_index/audit_v32_read_3.json（lane3 進行中）＝正常トランジェント。
