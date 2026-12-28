[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性検証結果

# INT-061-03-B1：静的適合性検証結果

- 実施日：2026-12-28（JST）
- 対象：HLDocS 0.6.1-preview、`hotfix/0.6.1-preview-document-generation`
- 基準SHA：`9a2d40c9e000ad3551da2800324bcd571216ddee`
- 候補SHA：`4b639912856bf72919d2457e6f8e21f33c96c11c`
- テスト定義取得元：develop `1a4c51c79d896b0241d5f6b798e62b54b3246aae`、blob `0677d9bac1b0f28c5470f96af4d8fd02d0873504`
- 方法：GitHubから上記固定版を取得。文字列・行単位・表値・tree/blob SHAの機械照合と、仕様間の意味・適用条件の静的レビューを併用。実生成・UI操作・内部フェーズの動的観測は含まない。明示されたSTケースの合格条件だけを判定し、全規約適合性監査と混同しない。

## 1. 結果

| 分類 | 定義 | 実施 | PASS | FAIL | BLOCKED | NOT RUN |
|---|---:|---:|---:|---:|---:|---:|---:|
| ST | 15 | 15 | 13 | 2 | 0 | 0 |
| CT | 6 | 0 | 0 | 0 | 0 | 6 |
| RT | 14 | 0 | 0 | 0 | 0 | 14 |
| NG | 14 | 0 | 0 | 0 | 0 | 14 |
| 合計 | 49 | 15 | 13 | 2 | 0 | 34 |

B1静的適合性：FAIL。修正対象の合否は候補SHAに限定する。未解消FAILがあるため、候補の正式生成資産としての成立・mainマージを認めない。NG-007はB2候補が前提のため後続で実施する。

| テスト番号 | 判定 | 証跡・判断根拠 |
|---|---|---|
| B1-ST-001 | PASS | 01 §4.5–4.6、02 §2.1、04 §7.1/7.2/8.3、07 Phase 0／0.3a／0.4.0、11 §2.5、両prompt。対応modeを先に判定、個別4ルート優先、取得可能情報の先行取得、種別7定義の独立確認が明示されている。通常の共通仕様省略を種別仕様省略にしていない。 |
| B1-ST-002 | PASS | 04 §4.2/7.2/8.3、02 §7.2/8.1、07 §0.2、08 §1、11 §2.5を両promptと照合。document_type 8値、mode 2値、operation 3値、supported_modes 8項目、8種×2mode×2条件の32真偽値／各prompt、個別4行の再掲が一致。非対応5種のmetaは前段で拒否し、個別promptはspecに限定。 |
| B1-ST-003 | PASS | 共通template 18–30行の13行、基準版の該当範囲、03 §6.2.4唯一形が完全一致。DOCUMENT_BODY 1回、マーカー各1回。全体の差分は10・12・34行のみ（T-02承認3行）。ID・説明・他の全行不変。 |
| B1-ST-004 | PASS | spec template 16–18行はBEGIN／BODY_CONTENT／ENDの3行のみ。独立境界各1回、正順。範囲内に説明・命令・余分な空行なし。 |
| B1-ST-005 | PASS | 共通prompt 16–1135行、spec prompt 16–1147行。PROMPT_BEGIN/ENDは各文書で独立行各1回（文字列出現も各1回）・正順。メタ、タイトル、説明文、階層リンクは所定の範囲外。03 §6.4.1–2に対し用途・適用対象・前提条件を確認。 |
| B1-ST-006 | PASS | 07 §6の全文（Phase 0–7）を両promptで文字列一致確認。入力確定、抽出・無加工合成、束縛、単回展開、搬送、独立検査、合格成果物のみ出力の操作・非適用条件・新規／更新・停止／再試行がある。実行可否の実証ではない。再掲内のリンク不適合はST-014で別判定。 |
| B1-ST-007 | PASS | 03 §6.3.1–3、07 §4.3–4.4/5.4–5.5およびPhase 1–4、6.1.4。BODYは合成時だけDOCUMENT_BODY位置に入れ子可、構造と束縛値分離、使用位置の単回実体化と成果物リテラル保持が明示。 |
| B1-ST-008 | PASS | 01 §4.5に対しspec仕様 §1–3（意味論）、§4.3（構造・範囲解釈）、§2/4（出力境界・禁止）、§5（promptとの関係）、§9（成立条件・必要資産・不成立時）を照合。specテンプレート3行と個別promptの種別規則に整合。7/7。 |
| B1-ST-009 | PASS | 基準spec §1–3、§4.1–4.2、§6の本文一致を確認。候補§4.3/5/8/9および個別promptは必要な目的・対象・規範、禁止要素、任意章、更新時既存同一性と指定外保持を明記。固定章や空章/TODOを強制しない。 |
| B1-ST-010 | FAIL | 候補4資産＋spec仕様の5文書について、メタ5キー、transport無し、doc_id形式・既存ID、lang/種別/真偽、先頭末尾一致、実在目次、実体タイトル、空行を確認済。canonical_documentは真偽値、spec原則true（正規成果物か判定）で無条件trueではない。しかし03 §4 L119–120は新規階層のdocument_type仮置きを一律指定し、12の論理構造・導出優先順位および確定不能時確認と整合しない。両promptは12側を再掲。新規外枠の規則が一意でないためFAIL（T-04）。 |
| B1-ST-011 | PASS | 06 §4–7/9–12、spec §8、両promptの再作成・Traceability、07 Phase 3／6.2.1。spec単独の自律sec_id禁止、testspec初出・確定、対応sec_id後追い反映、既存ID維持、minutes/noteの派生ref_idと関係種別を確認。 |
| B1-ST-012 | PASS | 07 Phase 6/6.0/6.1–6.5/Phase 7および02 §3.1、05 §4/5、03 §6.2.4、両prompt。前後検査を独立化し、入力欠陥の再試行なし、生成結果欠陥のみ最大1回、最終NGは成果物出力禁止。05のN=max(3,M+1)を再掲し外側だけ除去、内側フェンスの文脈・長さ・閉鎖と回収原文を別検査。T-02の共通範囲13行と外枠実体の区別一致。UI表示・回収実証はNOT RUN。 |
| B1-ST-013 | PASS | index固有仕様 §5の明示要求なしガイド文禁止を07 §6.2.1.3/6.2.2および両promptに照合。template/promptの必須説明文は維持。index資産の全面適合判定ではなく、既存index仕様のtransport欄などはB2で別途是正。 |
| B1-ST-014 | FAIL | 基準共通promptの :contentReference[oaicite:…] は18件、候補の両promptでは0件。必要判定表・Phase規則は本文に再掲。だが再掲中の共通ドキュメント構造リンク `./03_共通ドキュメント構造.md` が両promptの物理配置から解決不能（2件）。固定treeで不存在を検証。09 §2/5.1のナビゲーション整合要求を満たさない（T-03）。正当な固定形内の目次プレースホルダは未解決リンクに数えない。 |
| B1-ST-015 | PASS | 基準・候補とも53 blob。全tree SHA比較とGitHub compareが一致し変更10文書のみ。追加削除なし、VERSION同一、代替共通資産5件と残る5種の仕様・資産15件同一。05の差分は264–265行の2行のみ、共通templateはT-02の外枠3行のみ。 |

## 2. 不適合と修正候補（承認前）

### T-03：生成プロンプトの実参照先不整合（ST-014）

- [共通生成プロンプト L903](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L903) および [spec生成プロンプト L915](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L915)：`[共通ドキュメント構造](./03_共通ドキュメント構造.md)` を07のPhase 6から再掲している。
- 共通側で解決される `docs/ja-JP/テンプレート/00_共通/03_共通ドキュメント構造.md`、spec側の `docs/ja-JP/テンプレート/10_document_type/spec/03_共通ドキュメント構造.md` は、候補treeに存在しない。正本は `docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md` にあり、07自身からの相対リンクは成立。旧18件の除去は成立しているため別の不適合である。
- 推奨最小修正案：07 §6.2.1の当該リンクを論理名称と章番号による自然文に置き換え、両promptの再掲にも同じ変更を反映する。正本への参照は論理名称で特定でき、既に判断規範を再掲済み。Phase再掲部の全文一致を維持できる。別案は07の正本リンクを保持し、両promptの相対パスを各配置先に修正する（再掲のリンクのみ意味等価として検査する必要がある）。

### T-04：新規階層の決定規則の不整合（ST-010）

- [03 §4 L119–120](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md#L119-L120) は新規階層をdocument_type値で仮置きし、その実態修正を人間・ツール責務とする。
- [12 論理構造優先](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md#L63-L69)、[導出優先順位](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md#L317-L340)、[FAIL-FAST](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md#L480-L481) は、既知の論理階層を優先し、確定できない場合は推測せず利用者確認を要求する。両promptは12に従う明示・同階層文書・目次・提示フォルダ等の根拠で実体を決める。04の閉集合・型・IDと既存資産外枠の実体自体は適合。
- 推奨最小修正案：03 §4の旧仮置き2行および仮置き説明例を12の規則に統一する。確定条件を満たさない正規外枠の仮置き出力は許容しない。T-02の固定13行と既存階層の不変条件、12の導出規則は保持。両promptの規則も照合する。

修正案は未承認・未反映。候補範囲内の規約と資産の問題であり、追加の機構やv0.7.0 Core修正を提案しない。後続の0.7.0文書生成処理・論理階層検討に既に設けた未解決参照、文書構造・Traceabilityの観点で確認可能と見込む。今回、v0.7.0 Coreを再監査していない。

## 3. 機械照合の補助証跡

- 共通template範囲の境界込み固定13行一致：true；外枠変更行 10, 12, 34。
- spec本文範囲：BEGIN・BODY_CONTENT・END、3行。
- 共通・spec両promptのPhase 0–7正本§6完全一致：true（リンク先の実体照合は別）。
- 共通モード判定、required inputs：両promptで各項目一致。特別4行は11 §2.5と文字列一致。
- 禁止ツール依存参照：旧共通18、候補共通0、候補spec0。候補の実リンク切れ2（両prompt各1）。
- 候補4資産＋spec仕様のメタ5キー・既存doc_id・実体目次リンク確認：5/5。
- tree比較：基準・候補53 blob、変更10、追加削除0。非対象5種15文書および代替共通資産5文書不変。05の2行以外変更なし。

## 4. 正本取得一覧

候補SHA本文取得（22文書）：

| ファイル | blob SHA |
|---|---|
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `99c5e88997a8dff008f2b04f9c65ba32f4b4736b` |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `358a73693e3c76b8109ac46c1b17fb8831db9661` |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `8a7e3868f425905b45d7c6a8378b38f42b58bcf2` |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `9f2914fb850cdbc2a6d172eddcde0cc142d1420f` |
| [01_前提条件.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md) | `b42f786ee35d50790ed076dfeaea99a545a14531` |
| [02_生成プロンプト運用規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `06f5476425d7a8039452c2e90dd8929036e89ccb` |
| [03_共通ドキュメント構造.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md) | `76889e9e97415ff71c2b3fc43578f61c9c1bb1b7` |
| [04_LLM-MANAGEDブロック規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md) | `78492c2ec14ad8f4539ffd406af66fab4e826f70` |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | `c9d766321a60e4f2fad354b586cfc45f97b84021` |
| [06_Traceability規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/06_Traceability%E8%A6%8F%E7%B4%84.md) | `e335d64b4b5b6123fc51a6ba7441d3e7b56ce661` |
| [07_生成フェーズ実行規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md) | `ca35e6d65860804f5634dff47f6af7e20fe527ea` |
| [08_再作成時不変条件規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/08_%E5%86%8D%E4%BD%9C%E6%88%90%E6%99%82%E4%B8%8D%E5%A4%89%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `e11f528db8939e7d79822ece0b961c7bad8a95fb` |
| [09_prompt成立条件規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/09_prompt%E6%88%90%E7%AB%8B%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `13f06d5216e66a3d0b0ddd5fc71ad0a74b808d64` |
| [10_ENUM再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/10_ENUM%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `6a6cd874c96b8226de66b59ffd5597a0449c009d` |
| [11_判定テーブル再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/11_%E5%88%A4%E5%AE%9A%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `aeec08f03cf7a1cd2492dc4036a673bbc3219780` |
| [12_ドキュメント参照・ナビゲーション規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md) | `6a6d0be14390fc51c8e6274df709da9c6c5cd75c` |
| [13_成果物更新運用規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/13_%E6%88%90%E6%9E%9C%E7%89%A9%E6%9B%B4%E6%96%B0%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `04524b99d287a07c8d8b54e0fabcf24ab0607a77` |
| [14_LLM_WORKSPACE規約.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/14_LLM_WORKSPACE%E8%A6%8F%E7%B4%84.md) | `e6db6f1f39248fc4e3293dc863bf00a57adbcd8f` |
| [01_index_仕様.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/index/01_index_%E4%BB%95%E6%A7%98.md) | `b749d8866ecc46235a42e024ef5240c67a0f843b` |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `6dd4a1ead1412b6bed72b58d0c59b781b742e2ce` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/4b639912856bf72919d2457e6f8e21f33c96c11c/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |

基準SHA本文取得（7文書）：

| ファイル | blob SHA |
|---|---|
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `75a5bc02a44c327f3cb64df6fa3cbf6e7ba8c1e6` |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `d884a20379763841e19362b8d7071cf93371bb11` |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `2e1342de2f169645c01a2abdcf0051ee06b15ad0` |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `d02c2738668af4e3dfdc0b30a8042638a6693d0d` |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | `5eea934162dfdd67cef5c73fde848e6c34a05114` |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `b610079aa87e3854f7cfb9ca383e0fca6fc4e2df` |

- [基準・候補のGitHub差分](https://github.com/mayusaki3/HLDocS/compare/9a2d40c9e000ad3551da2800324bcd571216ddee...4b639912856bf72919d2457e6f8e21f33c96c11c)
- [修正設計](./HLDocS_INT-061-03_共通・spec修正設計.md)
- [テストケース](./HLDocS_INT-061-03_共通・specテストケース.md)

## 5. 次工程

T-03/T-04の対応方針を利用者確認し、承認後に最小修正・テスト条件整合・新候補SHA固定の上、ST-001〜015を再評価する。PASS済の13ケースも新候補の合格として無条件に引き継がない。CT/RT/NG、B2、mainマージは保留。修正対象外の0.7.0再構成作業も中断を維持。

---
[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性検証結果
