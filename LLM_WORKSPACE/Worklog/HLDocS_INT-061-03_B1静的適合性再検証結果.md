[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性再検証結果

# INT-061-03-B1：静的適合性再検証結果（T-03/T-04）

- 日付：2026-12-28（JST）
- 対象：HLDocS 0.6.1-preview、`hotfix/0.6.1-preview-document-generation`
- 基準SHA：`9a2d40c9e000ad3551da2800324bcd571216ddee`
- 旧候補SHA：`4b639912856bf72919d2457e6f8e21f33c96c11c`、[旧検証結果](./HLDocS_INT-061-03_B1静的適合性検証結果.md)（13 PASS / 2 FAIL）
- 新候補SHA：`fd35e6e8601f0ff975a268aa00e088e76272f662`（T-03/T-04反映）
- テスト定義：develop `0e787410185e4b62698aae70810698212179b0b9`、blob `308ca7ed66524caebb31e2067a11597c80863eb5`。利用者A案承認後、実装前にST-010/014/015の期待条件を明確化済。
- 方法：新候補固定SHAから本文22文書、基準SHAから比較用7文書、両treeを再取得。各本文のblob SHAをtreeと照合。全15ケースを機械照合・規範文面の静的レビューによって再判定した。旧候補の判定をそのまま新候補へ引き継いだものではない。正式LLM生成・UI回収・内部処理の動的観測は含まない。

## 1. 結果

| 区分 | 定義 | 実施 | PASS | FAIL | BLOCKED | NOT RUN |
|---|---:|---:|---:|---:|---:|---:|---:|
| ST | 15 | 15 | 15 | 0 | 0 | 0 |
| CT | 6 | 0 | 0 | 0 | 0 | 6 |
| RT | 14 | 0 | 0 | 0 | 0 | 14 |
| NG | 14 | 0 | 0 | 0 | 0 | 14 |
| 合計 | 49 | 15 | 15 | 0 | 0 | 34 |

B1静的適合性：PASS（規定15ケースの範囲、新候補固定SHA限定）。正式生成動作合格、全規約適合、mainマージ可能を意味しない。

| テスト番号 | 判定 | 新候補の根拠 |
|---|---|---|
| B1-ST-001 | PASS | 01 §4.5–4.6、02 §2.1、04 §7.1/7.2/8.3、07 Phase 0/0.3a/0.4.0、11 §2.5、両prompt。対応modeを先に判定、個別4ルートの優先、取得可能情報の先行取得、種別7定義の独立確認が明示。共通仕様省略を種別仕様省略にしていない。 |
| B1-ST-002 | PASS | 04・02/07/08のENUM、04 §7.2/8.3および11 §2.5と両promptの値を再抽出比較。各promptでdocument_type 8値、mode 2値、operation 3値、supported_modes 8項目、required inputs 32真偽値と4固有行が一致。非対応5種のmetaは前段で拒否、個別promptはspec限定。 |
| B1-ST-003 | PASS | 共通template 18–30行の固定13行が基準版および03唯一形に完全一致。境界各1回、DOCUMENT_BODY 1回、基準版から外枠3行（10/12/34）のみ変更。doc_id、説明文、その他全行不変。 |
| B1-ST-004 | PASS | spec template 16–18行にBEGIN/BODY_CONTENT/ENDの3行のみ。境界独立行各1回・正順、範囲内説明/命令/余分な空行なし。 |
| B1-ST-005 | PASS | 共通prompt 16–1135行、spec prompt 16–1147行。各境界独立行各1回・正順。メタ、タイトル、用途・適用対象・前提の説明、階層リンクは範囲外。03 §6.4.1–2に適合。 |
| B1-ST-006 | PASS | 07 §6から全Phase 0～7の再掲を抽出し両promptと全文一致。入力・抽出・合成・束縛・実体化・Transport・検査・出力の手順、非適用、新規/更新、停止/再試行を再確認。T-03による参照の修復は実行規則を変更しない。 |
| B1-ST-007 | PASS | 03 §6.3.1–3、07 Phase 1–4/§6.1.4で、合成時のみBODY入れ子、境界を含む無加工差込、Phase 3構造と値の分離、Phase 4所定位置一度だけ実体化、成果物リテラル保持を確認。 |
| B1-ST-008 | PASS | 01 §4.5の必須定義に対しspec §1–3（意味論）、§4.3（本文構造・範囲解釈）、§2/4（出力境界・禁止事項）、§5（prompt関係）、§9（成立条件・不成立時・必須資産）を再照合。個別template/個別promptに対応、7/7。 |
| B1-ST-009 | PASS | 基準specと候補specの§1–3、§4.1–4.2、§6に差分なし。追加済§4.3/5/8/9およびspec promptで必要な目的・対象・規範、章自由度、指定外保持、禁止事項を確認。不要な固定章・空章・TODOの強制なし。 |
| B1-ST-010 | PASS | T-04修正確認。4資産＋spec仕様の5文書のメタ5キー、transport無し、doc_id形式/基準ID、lang/種別/真偽、先頭末尾同一、実タイトル、実在目次と構造空行を照合。canonical_documentは真偽、spec原則trueで無条件trueでない。03 §4は12に従い論理階層と階層リンクを確定、仮置き・未確定の正式生成を禁止。両promptに同じ禁止とFAIL-FAST・利用者確認・既存出力境界を確認。12、03 §4.1、08、不変項目に追加変更なし。 |
| B1-ST-011 | PASS | 06 §4–7/9–12、07 Phase 3、spec §8、両promptでspec単体の自律sec_id禁止、testspec初出・確定、対応sec_id反映、既存ID維持とminutes/note派生ref_id・関係種別を再確認。 |
| B1-ST-012 | PASS | 07 Phase 6/§6.0/6.1–6.5/Phase 7、02 §3.1、05 §4/5、03 §6.2.4、両promptの契約と最終実体の独立検査、入力欠陥再試行なし、結果欠陥最大1回、不適合成果物出力禁止を再確認。N=max(3,M+1)、外側開始終了一致と原文回収、内側正当フェンスを別検査。T-02の固定13行と外枠実体区別を保持。UI実証未実施。 |
| B1-ST-013 | PASS | index §5の明示要求なしガイド文禁止、07 §6.2.1.3/6.2.2、両promptのtemplate/prompt必須説明文とindex固有条件を照合。B2の個別資産の総体適合検査は別工程。 |
| B1-ST-014 | PASS | T-03修正確認。旧共通promptのツール依存参照18件は候補両prompt0件。07 §6.2.1と両promptの対象相対リンクは論理名称・第2章の自然文参照に置換済。実リンクは4資産＋spec仕様で10件、全て候補treeで存在確認（正当なテンプレート・再掲の目次プレースホルダ6件を除外）。共通Phase再掲は全文一致、判定表再掲・操作規則を維持。 |
| B1-ST-015 | PASS | 基準・候補53 blob、追加削除なし、累計10承認文書のみ、直前版との差分4文書（03 §4、07 §6.2.1、両prompt各2行の差し替え）とGitHub compare一致。VERSION、代替共通資産5、残り5種の15文書、05 T-01差分2行、共通template固定13行およびT-02外枠3行不変。 |

## 2. T-03/T-04修正・確認箇所

| 項目 | 修正位置（新候補固定SHA） | 確認 |
|---|---|---|
| T-03 | [07 §6.2.1](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L908)、[共通prompt](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L903)、[spec prompt](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L915) | 論理名称・第2章に統一、両prompt実リンク切れ0件、共有Phase全文一致 |
| T-04 | [03 §4](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md#L119-L120)、[共通prompt](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L184)、[spec prompt](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L196) | 12の導出・確認・FAIL-FASTに統一。仮置き正規出力禁止、既存出力境界と不変条件維持 |

T-03/T-04は静的再検証で解消。修正対象は既承認の4文書（累計10文書）。v0.7.0 Core・中断作業の正本は変更していない。この工程でCoreを再監査したわけではない。

## 3. 機械照合証跡概要

- 共通COMMON範囲：13行、03/Baseline/候補一致、旧基準との差分外枠10/12/34行のみ。spec BODY範囲3行。
- 両prompt ENUM 8/2/3、supported_modes 8項目、required inputs 32真偽値＋4固有入力行：一致。各8 Phase、07 §6と全文一致、PROMPT境界各1回。
- 旧ツール依存参照18→0（候補両prompt）、旧候補のリンク切れ2→0。5文書の実目次リンク10件解決、テンプレートの正当なリテラル6件は実参照から除外。
- 5文書のメタ5キー・既存doc_id・外枠実体：適合。
- 全tree基準・候補53 blob、累計変更10、旧候補との差分4、追加・削除0。VERSION、非対象の5種15文書および代替共通資産5件不変。05差分264–265行のみ。

## 4. 取得正本一覧

候補固定SHA（22文書）：

| ファイル | blob SHA |
|---|---|
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `99c5e88997a8dff008f2b04f9c65ba32f4b4736b` |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `0e3421b863843ccdd90321c18f5a7e9d4c5db6bd` |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `8a7e3868f425905b45d7c6a8378b38f42b58bcf2` |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `53c2f6a6d50a5bd2f2c6a29a207a6f637f6aaca5` |
| [01_前提条件.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md) | `b42f786ee35d50790ed076dfeaea99a545a14531` |
| [02_生成プロンプト運用規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `06f5476425d7a8039452c2e90dd8929036e89ccb` |
| [03_共通ドキュメント構造.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md) | `8a9aa1b56859caa3969651a2f3ae39b0d0a51d14` |
| [04_LLM-MANAGEDブロック規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md) | `78492c2ec14ad8f4539ffd406af66fab4e826f70` |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | `c9d766321a60e4f2fad354b586cfc45f97b84021` |
| [06_Traceability規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/06_Traceability%E8%A6%8F%E7%B4%84.md) | `e335d64b4b5b6123fc51a6ba7441d3e7b56ce661` |
| [07_生成フェーズ実行規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md) | `2ad79620f1ac041b801bba741e5d2f04fc66539e` |
| [08_再作成時不変条件規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/08_%E5%86%8D%E4%BD%9C%E6%88%90%E6%99%82%E4%B8%8D%E5%A4%89%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `e11f528db8939e7d79822ece0b961c7bad8a95fb` |
| [09_prompt成立条件規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/09_prompt%E6%88%90%E7%AB%8B%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `13f06d5216e66a3d0b0ddd5fc71ad0a74b808d64` |
| [10_ENUM再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/10_ENUM%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `6a6cd874c96b8226de66b59ffd5597a0449c009d` |
| [11_判定テーブル再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/11_%E5%88%A4%E5%AE%9A%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `aeec08f03cf7a1cd2492dc4036a673bbc3219780` |
| [12_ドキュメント参照・ナビゲーション規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md) | `6a6d0be14390fc51c8e6274df709da9c6c5cd75c` |
| [13_成果物更新運用規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/13_%E6%88%90%E6%9E%9C%E7%89%A9%E6%9B%B4%E6%96%B0%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `04524b99d287a07c8d8b54e0fabcf24ab0607a77` |
| [14_LLM_WORKSPACE規約.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/14_LLM_WORKSPACE%E8%A6%8F%E7%B4%84.md) | `e6db6f1f39248fc4e3293dc863bf00a57adbcd8f` |
| [01_index_仕様.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/index/01_index_%E4%BB%95%E6%A7%98.md) | `b749d8866ecc46235a42e024ef5240c67a0f843b` |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `6dd4a1ead1412b6bed72b58d0c59b781b742e2ce` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |

基準固定SHA（7文書）：

| ファイル | blob SHA |
|---|---|
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `75a5bc02a44c327f3cb64df6fa3cbf6e7ba8c1e6` |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `d884a20379763841e19362b8d7071cf93371bb11` |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `2e1342de2f169645c01a2abdcf0051ee06b15ad0` |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `d02c2738668af4e3dfdc0b30a8042638a6693d0d` |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | `5eea934162dfdd67cef5c73fde848e6c34a05114` |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `b610079aa87e3854f7cfb9ca383e0fca6fc4e2df` |

- [今回修正の差分](https://github.com/mayusaki3/HLDocS/compare/4b639912856bf72919d2457e6f8e21f33c96c11c...fd35e6e8601f0ff975a268aa00e088e76272f662)
- [基準版からの累計差分](https://github.com/mayusaki3/HLDocS/compare/9a2d40c9e000ad3551da2800324bcd571216ddee...fd35e6e8601f0ff975a268aa00e088e76272f662)
- [修正設計](./HLDocS_INT-061-03_共通・spec修正設計.md)
- [テスト定義](./HLDocS_INT-061-03_共通・specテストケース.md)

## 5. 次工程

利用者確認後に同一固定候補SHAでB1契約フィクスチャ CT-001～006を実施する。その後、実生成RT、異常NGを順次実施し、B2の5種と全6種検証を経てmainマージ判断。NG-007はB2適合候補が前提。動的な検証手段がないものはBLOCKEDとし静的結果で代替しない。v0.7.0作業は保留。

---
[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性再検証結果
