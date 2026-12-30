[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性再検証結果（T-05/T-06）

# INT-061-03-B1：静的適合性再検証結果（T-05/T-06）

- 日付：2026-12-30（JST）
- 対象：HLDocS 0.6.1-preview、hotfix/0.6.1-preview-document-generation
- 基準：`9a2d40c9e000ad3551da2800324bcd571216ddee`、直前候補：`fd35e6e8601f0ff975a268aa00e088e76272f662`、新候補：`b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`
- 承認済設計・テスト定義：develop `2555c528d499a0e46745e503d37947021528665e`、設計blob `8a271b957677f9b573c31d05e7d8ef2ae24e248a`、テストblob `fab1b2d43eb9fb4c867b053a9fec29b0f32b748c`。
- 方式：新候補の全22対象文書および基準7文書、全treeを固定して取得・照合し、全15ケースを機械照合（文字列・マーカー・メタ・パス解決・tree差分）と規範文面の静的レビューにより再判定した。旧判定の自動継承は行わない。承認された5文書の適用とSTのみ実施。

## 1. 結果

| 分類 | 定義 | 実施 | PASS | FAIL | BLOCKED | NOT RUN |
|---|---:|---:|---:|---:|---:|---:|
| ST | 15 | 15 | 15 | 0 | 0 | 0 |
| CT | 6 | 0 | 0 | 0 | 0 | 6 |
| RT | 14 | 0 | 0 | 0 | 0 | 14 |
| NG | 14 | 0 | 0 | 0 | 0 | 14 |
| 合計 | 49 | 15 | 15 | 0 | 0 | 34 |

| テスト番号 | 判定 | 根拠 |
|---|---|---|
| B1-ST-001 | PASS | 01 §4.5–4.6、02 §2.1、04 §7.2/8.3、07 Phase 0/0.3a/0.4.0、11 §2.5と両prompt：対応mode→処理別入力→取得→成立判定。共通4経路の優先と個別種別定義の独立確認を保持。 |
| B1-ST-002 | PASS | 各promptのENUM 8/2/3（document_type/mode/operation）、supported_modes 8、required inputs 3グループを8種×4真偽（32値）へ対応、11 §2.5の4行の全文が正本と一致。非対応5種meta先行拒否・spec限定も確認。Transport・canonical_document・relを対応規約と照合。 |
| B1-ST-003 | PASS | COMMON固定13行は03 §6.2.4の唯一形と基準版に完全一致。DOCUMENT_BODY 1回、基準との差分は外枠10/12/34行のみ。ID・説明・その他不変。 |
| B1-ST-004 | PASS | spec templateのBODY_BEGIN/BODY_CONTENT/BODY_END 3行だけ。独立マーカー各1回、正順、範囲内の命令・説明・余分な空行なし。 |
| B1-ST-005 | PASS | 両promptのPROMPT開始終了独立行各1回、正順。メタ・階層・タイトル・用途・前提説明は範囲外。 |
| B1-ST-006 | PASS | 07と両promptでPhase 0〜7が910行全文一致。入力、抽出、合成、束縛、実体化、Transport、独立検査、出力の手順と非適用・停止を照合。T-05/T-06でPhase 3リンク確定、Phase 4再変換なし、6.2.1位置別検査を明示。 |
| B1-ST-007 | PASS | 03 §6.3・07 Phase 1〜4：合成時のみBODY入れ子、本文値・外枠値の分離、旧正本の保持情報と本文判断根拠の区別、所定位置単回実体化・成果物リテラル保持、本文リンクの確定時のみ再表現。 |
| B1-ST-008 | PASS | 01 §4.5に対してspec §1–3、4.3、2/4、5、9に7/7必須定義と不成立時の扱い。spec templateとpromptに対応。 |
| B1-ST-009 | PASS | 基準spec §1–3、4.1–4.2、6の規範本文一致（4.3追加に伴う区切り位置移動を除く）。対象・目的・規範、章の自由度、禁止事項、指定外保持を確認。固定空章・TODOの強制なし。 |
| B1-ST-010 | PASS | 対象5文書のメタ5キー・既存doc_id、lang、型、タイトル、先頭末尾リンク一致と外枠空行を確認。transport無し。canonical_documentを無条件trueにしない。03 §4・12・両promptは論理優先、仮置き禁止、確定不能時確認。07 §6.2.1は外枠の位置別検査・不変項目・本文代替禁止。 |
| B1-ST-011 | PASS | 06 §4–7/9–12、spec §8、両promptでspec単体sec_id自律付与禁止、testspec初出確定・後追い反映、既存ID保持、minutes/note根拠ref_id・rationale/derivationを確認。 |
| B1-ST-012 | PASS | 07 Phase 6/6.2.1/6.3–6.5とPhase 7、02出力、05 §4/5：契約と最終実体の独立検査、入力欠陥再試行なし、結果欠陥最大1回・不適合出力禁止。N=max(3,M+1)、外側フェンスと回収本文を別検査。内部参照・再掲・外枠欠損は既存STRUCTURE_ERROR/INVARIANT_ERROR、追加カテゴリなし。実UI検証未実施。 |
| B1-ST-013 | PASS | index §5と07 §6.2.1.3/6.2.2・両prompt：明示なしガイド文追加禁止、template/promptの独立説明文必須を保持。B2資産全体の適合検査は別工程。 |
| B1-ST-014 | PASS | 旧共通promptのツール依存参照18→候補両prompt0。5文書の実目次リンク10件すべてtreeで存在、記法例・固定プレースホルダを除外。元規約4実リンク（02 L439/L444、04 L39、07 L1154）すべて解決、02重複表示名解消。異配置の相対パス再表現・参照先同一性・逐語値の保持を02/12/07/両promptで照合。旧相対パスのまま共通prompt位置なら不成立。T-03の論理名＋章参照を維持。実生成されたRT-009リンクの再検証は未実施。 |
| B1-ST-015 | PASS | 基準・候補53 blob、追加削除なし、基準から承認11文書のみ、直前候補との差分5文書のみ。5文書全内容は設計§12.2から組み立てた適用本文と一致。VERSION、05の既存T-01差分、共通template既存T-02、T-03/04、非対象資産は保持。 |

B1静的適合性：PASS（固定候補、定義15ケースの範囲）。正式生成動作・UI回収合格・全体適合・mainマージ可能は意味しない。直前候補の32 PASS/2 FAIL/1 BLOCKED/14 NOT RUNは履歴であり、新候補の合格数は15/49である。

## 2. T-05/T-06参照照合

元規約の各実リンクは固定候補treeから参照先が存在することを確認した。下表の再表現は共通promptを生成する場合の期待例（機械的パス解決）であり、実生成成果物の検査結果ではない。

| 元規約 | 表示名 | 元相対パス | 共通prompt位置からの期待相対パス |
|---|---|---|---|
| [02_生成プロンプト運用規約.md L439](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L439) | 生成フェーズ実行規約 | `./07_生成フェーズ実行規約.md` | `../../仕様/00_共通/07_生成フェーズ実行規約.md` |
| [02_生成プロンプト運用規約.md L444](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L444) | 生成フェーズ実行規約 | `./07_生成フェーズ実行規約.md` | `../../仕様/00_共通/07_生成フェーズ実行規約.md` |
| [04_LLM-MANAGEDブロック規約.md L39](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md#L39) | 共通ドキュメント構造 | `./03_共通ドキュメント構造.md` | `../../仕様/00_共通/03_共通ドキュメント構造.md` |
| [07_生成フェーズ実行規約.md L1154](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L1154) | LLM-MANAGED ブロック規約 | `./04_LLM-MANAGEDブロック規約.md` | `../../仕様/00_共通/04_LLM-MANAGEDブロック規約.md` |

元規約位置での4リンクの実在・同一対象を確認。共通promptの位置で元相対パスをそのまま使うと解決できない。T-05の規範明確化とT-06外枠位置別検査については静的合格。RT-009/010の再生成とその実体の合格は未確認。

## 3. 全tree差分

基準・直前・新候補すべて53 blob。基準との差分は次の11文書のみ、直前との差分は5文書のみ。基準からの追加削除なし。

| ファイル | 状態 |
|---|---|
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | 既存承認差分保持 |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | T-05/T-06更新 |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | 既存承認差分保持 |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | T-05/T-06更新 |
| [01_前提条件.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md) | 既存承認差分保持 |
| [02_生成プロンプト運用規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | T-05/T-06更新 |
| [03_共通ドキュメント構造.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md) | 既存承認差分保持 |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | 既存承認差分保持 |
| [07_生成フェーズ実行規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md) | T-05/T-06更新 |
| [12_ドキュメント参照・ナビゲーション規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md) | T-05/T-06更新 |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | 既存承認差分保持 |

- [基準→新候補](https://github.com/mayusaki3/HLDocS/compare/9a2d40c9e000ad3551da2800324bcd571216ddee...b274e2fbc9d169aca3de88108fcc60ed5c3ff46f)
- [直前候補→新候補](https://github.com/mayusaki3/HLDocS/compare/fd35e6e8601f0ff975a268aa00e088e76272f662...b274e2fbc9d169aca3de88108fcc60ed5c3ff46f)
- VERSION、代替prompt、残り5種・他プロジェクトは未変更。v0.7.0 Core・再構成正本・中断作業は変更なし。この工程でCore再監査は行わない。

## 4. 新候補取得正本（22文書）

| ファイル | blob SHA |
|---|---|
| [共通ドキュメントテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `99c5e88997a8dff008f2b04f9c65ba32f4b4736b` |
| [共通ドキュメント生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `b8d86d0ee7be8f25422fee90245a4292160dd85a` |
| [specテンプレート.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md) | `8a7e3868f425905b45d7c6a8378b38f42b58bcf2` |
| [spec生成プロンプト.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md) | `049d1b04e8c12b21409e048c093d5db98d6c73df` |
| [01_前提条件.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md) | `b42f786ee35d50790ed076dfeaea99a545a14531` |
| [02_生成プロンプト運用規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `f66129cd116d521e0eecb81ccabae3c3bb773b34` |
| [03_共通ドキュメント構造.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md) | `8a9aa1b56859caa3969651a2f3ae39b0d0a51d14` |
| [04_LLM-MANAGEDブロック規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md) | `78492c2ec14ad8f4539ffd406af66fab4e826f70` |
| [05_Transport_Encoding規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md) | `c9d766321a60e4f2fad354b586cfc45f97b84021` |
| [06_Traceability規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/06_Traceability%E8%A6%8F%E7%B4%84.md) | `e335d64b4b5b6123fc51a6ba7441d3e7b56ce661` |
| [07_生成フェーズ実行規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md) | `ca7c14080c8a51b535547bfb66a481482df46e2f` |
| [08_再作成時不変条件規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/08_%E5%86%8D%E4%BD%9C%E6%88%90%E6%99%82%E4%B8%8D%E5%A4%89%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `e11f528db8939e7d79822ece0b961c7bad8a95fb` |
| [09_prompt成立条件規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/09_prompt%E6%88%90%E7%AB%8B%E6%9D%A1%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `13f06d5216e66a3d0b0ddd5fc71ad0a74b808d64` |
| [10_ENUM再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/10_ENUM%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `6a6cd874c96b8226de66b59ffd5597a0449c009d` |
| [11_判定テーブル再掲要件規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/11_%E5%88%A4%E5%AE%9A%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md) | `aeec08f03cf7a1cd2492dc4036a673bbc3219780` |
| [12_ドキュメント参照・ナビゲーション規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/12_%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E5%8F%82%E7%85%A7%E3%83%BB%E3%83%8A%E3%83%93%E3%82%B2%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E8%A6%8F%E7%B4%84.md) | `fee38cea172f62b7a330efb45186067a027d7af4` |
| [13_成果物更新運用規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/13_%E6%88%90%E6%9E%9C%E7%89%A9%E6%9B%B4%E6%96%B0%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md) | `04524b99d287a07c8d8b54e0fabcf24ab0607a77` |
| [14_LLM_WORKSPACE規約.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/14_LLM_WORKSPACE%E8%A6%8F%E7%B4%84.md) | `e6db6f1f39248fc4e3293dc863bf00a57adbcd8f` |
| [01_index_仕様.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/index/01_index_%E4%BB%95%E6%A7%98.md) | `b749d8866ecc46235a42e024ef5240c67a0f843b` |
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `6dd4a1ead1412b6bed72b58d0c59b781b742e2ce` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |

基準7文書は固定基準tree照合済み（[固定正本](https://github.com/mayusaki3/HLDocS/tree/9a2d40c9e000ad3551da2800324bcd571216ddee)）。参照した基準と直前候補の証跡は[従来の静的結果](./HLDocS_INT-061-03_B1静的適合性再検証結果.md)を保持する。

## 5. 次工程

利用者確認後、同一固定SHAでCT-001～006を実施。続いてRT14件、NG14件を各工程として進める。RT-013は実UI復元の実証が必要。NG-007はB2候補前提、NG-013/014は観測不能時BLOCKED。B2およびmainマージは未実施。

---

[SavePoint](./savepoint.md) > [共通・spec生成経路テストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1静的適合性再検証結果（T-05/T-06）
