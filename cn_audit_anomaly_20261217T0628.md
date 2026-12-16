# CN audit 2026-12-17 06:28–06:30 JST (cn_scan_20261217T0628_audit.json)

files 44082 / strict 7 / rare(non-JIS) 316 / hits_files 182。
05:49 scan(34329/strict2)比 +9753 files = content/works/ 層が site 実在（12-16 08:53 d1948e16d 導入）で今回スキャン包含。rare +187 は works/ 鏡像グリフ（嶰/螕/睪/注音/絵文字系）の二重計上増。

## strict 7 内訳
- baseline 許容 raw 逐語 4: 𠀋 full/YJ-T076/p3・類 full/YJ-T169/p1・類 works/無題_言理の妖精語りて曰く_2:18(原文逐語 mojibake)・变 full/YJ-T055/p1:1576(«…尾行したり变化して…» Tally 原文逐語=author 表記、12-16 07:37 監査で raw verbatim 判定済み)
- 逐語引用 1: works/中華的鉄人:18 «GOYURA派醤妹以纪中华料理…»（中国語原文逐語・「」内・適法）
- **生成侧未修復リーク 2（12-16 21:45 検出から継続・chain 側再提出）**:
  - works/オルガンローデの記述.md:18 «…構成する物质と記述する投稿» 质→質
  - works/紀神の性質.md:18 «…紀神の武力神的性质を簡潔に述べる» 性质→性質
  - 源台帳側も未正規化（実測確認）: work/yuragi/L1/runs/20261120T0902_l1works/works/*:17・20261122T0533_l1works/works/*:17 の 2 計 4 件。12-16 23:15 レポートの old/works 版リークが works/ 新出版にそのまま継承。
  - 対処: 源台帳 works/*:17 掲載文脈行に CN2JP(质→質) 正規化 → publish 再出版。publish emit の cn_gate strict ゲートで body 行も弾くこと。

## jobs
- chain v151 稼働中（lock Alive・data/chain_v151.log 06:27:17 AGG_EXIT/APPLY_EXIT 進行、audit v32 再判定 lane2・leaf 3533）。watch_v151 bash pid 16056/808 生存（proc_3bd0f736f002/proc_03e0bc7de891、12-16 23:15 の exit-1 再監視系は収束済み）。
- Strata 127.0.0.1:8080 応答あり（/v1/models・/slots は API key 必須=稼働正常応答）。

## git
- site HEAD ebcbc65c5 = origin/main（sync、porcelain 0）。
- work HEAD 2f1d572a6 = origin/main（sync）、dirty 8 = chain ログ 2 + v151 lane 台帳 4 + scripts/chain_v151.sh + audit レーン（飛行中・正常）。

## chain 側アクション要
(a) 源台帳 20261120T0902/20261122T0533 works/*:17 の 质 正規化（CN2JP body 込み）、(b) 正規化後 works/ 層 publish 再出版、(c) 次監査で site works/ の 质/纪 消滅を確認。
