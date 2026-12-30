[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1契約フィクスチャ再検証結果（T-05/T-06）

# INT-061-03-B1：契約フィクスチャ再検証結果（T-05/T-06）

- 日付：2026-12-31（JST）
- 利用者「OK」により、同一固定候補のCT-001～006を再実行した。
- 対象：HLDocS 0.6.1-preview / hotfix/0.6.1-preview-document-generation
- main基準：`9a2d40c9e000ad3551da2800324bcd571216ddee`、固定候補：`b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`、開始時develop：`7101fbfa19629e523dc82170e84f726605403291`
- テスト定義blob：`16888ca2ae5daef2bb709deab085b02e91e4b1b1`、前回CT結果blob：`a90a4114417628188e70b71f8f10f50e34c30c6b`、ST結果blob：`ac45c7e4bce6efb5e5b9b8d2f1bab0225c7d62ed`
- 候補のVERSION、共通仕様14、共通・spec資産4、spec仕様、目次の21文書を固定SHAから再取得。候補tree（53 blob、truncated=false）と全21文書の返却blobを照合し、実行前に全21文書のUTF-8 Git blob SHAを再計算した。developの比較用Worklog4文書もtreeと照合済み。
- 実行環境：Linux、Python 3.12.16、pandoc 3.1.11.1（commonmark JSON AST）。前回の記録済みコードを新候補で実行し、F5追加条件を別のフィクスチャランナーで実行。実LLMの内部処理・正式文書生成、実UI、NG動的試験の代替ではない。実行プログラム自体は検証用一時コードでありHLDocSの実装ではない。

## 1. 結果

| テスト番号 | 判定 | 照合条件数 | 根拠 |
|---|---|---:|---|
| B1-CT-001 | PASS | 5 | COMMON 13行、BODY 3行、合成15行。DOCUMENT_BODY位置のみ置換、その他12行・BODY境界無加工。 |
| B1-CT-002 | PASS | 16 | 元テスト全条件、F5 Phase 3構造バイト同一、旧外枠値と本文値の分離、必須値・余剰/欠落キー判定、同一参照先と既存目次解決。追加の旧prompt外枠取得例では旧本文を参照根拠に使わない。 |
| B1-CT-003 | PASS | 11 | 元F2の記法3種保持、F5の全文・本文の独立期待値一致。Phase 3確定リンクを変更せず、インライン/コードブロック例、固定プレースホルダ、外部出典、F4機械参照を保持。 |
| B1-CT-004 | PASS | 5 | 共通template固定13行、共通promptのPROMPT範囲1135行を含む全体を不消費。元資産とバイト一致。 |
| B1-CT-005 | PASS | 12 | 前/後検査2×2、F5正常・7不正変種、および実規約参照の正常/変更2変種を独立検査。別実在文書、リンク切れ、欠損箇所、外枠欠損、不変参照変更のすべてを拒否。 |
| B1-CT-006 | PASS | 2 | F3 M=0～5の6変種でN=3,3,3,4,5,6、CommonMark単一CodeBlock解析・原文バイト回収一致。実UIは未実施。 |

全6件PASS / 0 FAIL / 0 BLOCKED。条件数計51は一部の変種集約を含む検査キー数であり、テスト番号を増やしたものではない。新候補のST15と合算21/49 PASS、RT/NG計28 NOT RUN。旧候補の結果は履歴であり、新候補へ継承しない。

## 2. 追加回帰条件（CT-002/003/005）

### F5 合成例

- 元規約側のSrc.md、Target.md（alpha）と生成側P.md、同名・同見出しの別Target.mdを固定した仮想配置。両Targetの内容とblobは異なる。目標参照を元規約の位置から独立解決し、期待パスと照合した。
- Phase 3は所定位置の構造（325 bytes、SHA-256 `e8c310faae2a77f508f1f09f5b3d7d216d76f04243663b641d313485ff8dd13f`）を変えず、旧正本の外枠値と本文値を別に確定する。旧prompt外枠を取り出す追加例は契約確認であり、完成したpromptとしての成立を主張しない。F4の専用testspec・対応specの確定アンカーは前回の検証用コピーから再取得し、機械参照例に使用。正式B2適合を意味しない。
- Phase 4例でリンクの確定文字列を本文値として1回展開。実リンクは `[対象](../../仕様/00_共通/Target.md#alpha)`。コード内の元表記2件、固定プレースホルダ、外部URL、機械参照は維持。期待全文・本文と一致。
- Phase 6例は最終実体のみと独立期待値・元の参照情報で、位置ごとの外枠検査、実リンクの対象・実在・見出し・blobを照合した。Markdown ASTで実リンクとコード例を識別した。見出し解決はF5の単純なASCII見出しalphaのみを対象とし、汎用のGitHubアンカー生成・Webアクセスは試験していない。

| 変種 | 期待 | 実測 | 判定 |
|---|---|---|---|
| normal | 受入 | 受入 | PASS |
| wrong-existing-document | 拒否 | 拒否 | PASS |
| broken-link | 拒否 | 拒否 | PASS |
| missing-fragment | 拒否 | 拒否 | PASS |
| missing-top-link | 拒否 | 拒否 | PASS |
| missing-h1 | 拒否 | 拒否 | PASS |
| five-blank-lines | 拒否 | 拒否 | PASS |
| top-bottom-mismatch | 拒否 | 拒否 | PASS |

正常な外枠のまま再掲実規約の参照対象を07から03へ変更した追加例も、正常版は受入、変更版は拒否（両方とも外枠適合）。前契約・後検査の2×2も従来どおり、両方適合のみ受入。これらの拒否は明示フィクスチャの判定であり、正式NG-013/014の再試行実行は検証していない。

### F5 実規約参照4件

| 元参照 | 表示名 | 元の相対パス | 生成先での相対パス | 判定 |
|---|---|---|---|---|
| [02_生成プロンプト運用規約.md L439](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L439) | 生成フェーズ実行規約 | `./07_生成フェーズ実行規約.md` | `../../仕様/00_共通/07_生成フェーズ実行規約.md` | PASS |
| [02_生成プロンプト運用規約.md L444](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L444) | 生成フェーズ実行規約 | `./07_生成フェーズ実行規約.md` | `../../仕様/00_共通/07_生成フェーズ実行規約.md` | PASS |
| [04_LLM-MANAGEDブロック規約.md L39](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md#L39) | 共通ドキュメント構造 | `./03_共通ドキュメント構造.md` | `../../仕様/00_共通/03_共通ドキュメント構造.md` | PASS |
| [07_生成フェーズ実行規約.md L1154](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L1154) | LLM-MANAGED ブロック規約 | `./04_LLM-MANAGEDブロック規約.md` | `../../仕様/00_共通/04_LLM-MANAGEDブロック規約.md` | PASS |

全4件が元規約位置と生成先位置で同一参照対象・同一blobに解決。元の相対パスを無変換で転記した場合は全4件解決不能。これは機械的な契約例であり、RT-009の実生成成果物の検査ではない。

## 3. 既存回帰条件

| 成果物 | 範囲行数 | 元本文bytes | 元SHA-256 | 全文一致 |
|---|---:|---:|---|---|
| template | 13 | 1238 | `ae0d83fe26453a3fc836650e0378974c5f6fd7498504da53cfab6d7829fe33e3` | PASS |
| prompt | 1135 | 64245 | `f9346697f1486768c0ce8e45b9b7d23da32af9d20dd149cc11a58ff05444c4a4` | PASS |

| M | N | 本文bytes | CommonMark構文 | 回収 |
|---:|---:|---:|---|---|
| 0 | 3 | 641 | PASS | PASS |
| 1 | 3 | 630 | PASS | PASS |
| 2 | 3 | 632 | PASS | PASS |
| 3 | 4 | 639 | PASS | PASS |
| 4 | 5 | 641 | PASS | PASS |
| 5 | 6 | 643 | PASS | PASS |

実UIコピー・downloadボタンは未試験。F3のCommonMark構文および外側フェンスのみ除去したバイト列の同一性を検査した。

## 4. 参照正本

[固定候補tree](https://github.com/mayusaki3/HLDocS/tree/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f)、[前回CTコード](./HLDocS_INT-061-03_B1契約フィクスチャ検証結果.md)、[承認テスト定義](./HLDocS_INT-061-03_共通・specテストケース.md)、[静的再検証](./HLDocS_INT-061-03_B1静的適合性再検証結果_T05-T06.md)。

| 文書 | Git blob SHA |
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
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `6dd4a1ead1412b6bed72b58d0c59b781b742e2ce` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |
| [VERSION](https://github.com/mayusaki3/HLDocS/blob/b274e2fbc9d169aca3de88108fcc60ed5c3ff46f/VERSION) | `5fae76cd9f31b3e466ba7f947e0c727293fc12a8` |

## 5. 再現情報と証跡

固定候補21文書を `candidate/` 以下の同一パスへ取得し、下記manifestを保存する。前回CTレポート§5の `~~~~~~python` で囲まれた実行コードを `old_runner.py` に保存（末尾LF）。F4専用検証用コピーは下記JSONのF4_testおよびF4_specに記録した原文を `fixture/制御値制限テスト仕様.md`、`fixture/旧正本.md` として復元する。以下の追加ランナーを `f5_runner.py` として保存し `python f5_runner.py > result.json` を実行する。PythonとPandocが必要。対象リポジトリへの書込は不要。

実行時SHA-256：
- old_runner.py: `921aa483d7c5be23c4c5f3801551918fa8542839988e3ec47435b5debcd8b632`
- f5_runner.py: `635c9729b05400ace193a551fbe489f94351f4e121a2a138c8b82a98e3a09e03`
- result.json: `b5436bcc8930ff5605c4a06df803ca9dd63ba8f8e1d9d1bc0fb6e430c4c5da3a`
- manifest.json: `ef1665bf49bd98ae33056cb699787bfb1c72fe5d12ab7ef481efd395bb824d1b`（末尾改行なし）

~~~~~~json
{"docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md":"8a7e3868f425905b45d7c6a8378b38f42b58bcf2","docs/ja-JP/仕様/00_共通/01_前提条件.md":"b42f786ee35d50790ed076dfeaea99a545a14531","docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md":"99c5e88997a8dff008f2b04f9c65ba32f4b4736b","docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md":"049d1b04e8c12b21409e048c093d5db98d6c73df","docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md":"f66129cd116d521e0eecb81ccabae3c3bb773b34","docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md":"b8d86d0ee7be8f25422fee90245a4292160dd85a","VERSION":"5fae76cd9f31b3e466ba7f947e0c727293fc12a8","docs/ja-JP/仕様/00_共通/06_Traceability規約.md":"e335d64b4b5b6123fc51a6ba7441d3e7b56ce661","docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md":"8a9aa1b56859caa3969651a2f3ae39b0d0a51d14","docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md":"e11f528db8939e7d79822ece0b961c7bad8a95fb","docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md":"78492c2ec14ad8f4539ffd406af66fab4e826f70","docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md":"ca7c14080c8a51b535547bfb66a481482df46e2f","docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md":"13f06d5216e66a3d0b0ddd5fc71ad0a74b808d64","docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md":"c9d766321a60e4f2fad354b586cfc45f97b84021","docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md":"6a6cd874c96b8226de66b59ffd5597a0449c009d","docs/ja-JP/目次.md":"bee76748a5838002a8efd994f6ffdaa88f782b5e","docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md":"e6db6f1f39248fc4e3293dc863bf00a57adbcd8f","docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md":"fee38cea172f62b7a330efb45186067a027d7af4","docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md":"aeec08f03cf7a1cd2492dc4036a673bbc3219780","docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md":"04524b99d287a07c8d8b54e0fabcf24ab0607a77","docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md":"6dd4a1ead1412b6bed72b58d0c59b781b742e2ce"}
~~~~~~

### 追加ランナー（実行コード）

~~~~~~python
"""B1-CT-001..006 contract fixture revalidation, not production HLDocS."""
from contextlib import redirect_stdout
from copy import deepcopy
from pathlib import Path, PurePosixPath
import hashlib
import io
import json
import posixpath
import re
import runpy
import subprocess
import sys

# Re-read the fixed-SHA copies and verify all 21 Git blobs.
manifest = json.loads(Path("manifest.json").read_text())
assets = {}
for path, sha in manifest.items():
    b = (Path("candidate") / path).read_bytes()
    assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == sha, path
    assets[path] = {"sha": sha, "content": b.decode("utf-8")}
assert len(assets) == 21 and assets["VERSION"]["content"] == "version: 0.6.1-preview\n"

# Execute the prior recorded runner afresh using new candidate bytes.
stdin0 = sys.stdin
sys.stdin = io.StringIO(json.dumps(assets, ensure_ascii=False))
capture = io.StringIO()
try:
    with redirect_stdout(capture):
        ns = runpy.run_path("old_runner.py")
finally:
    sys.stdin = stdin0
prior = json.loads(capture.getvalue())
expand, merged, ec = ns["expand"], ns["merged"], ns["ec"]
gitblob, sha256 = ns["gitblob"], ns["sha256"]

# F5 virtual directories and independent expected references from the approved plan.
srcdir = "docs/ja-JP/仕様/00_共通"
dstdir = "docs/ja-JP/テンプレート/00_共通"
src, dst = srcdir + "/Src.md", dstdir + "/P.md"
target, decoy = srcdir + "/Target.md", dstdir + "/Target.md"
target_text = "## alpha\n\n元の参照先。\n"
decoy_text = "## alpha\n\n別文書。\n"
link0 = "[対象](./Target.md#alpha)"
link1 = "[対象](../../仕様/00_共通/Target.md#alpha)"
# Fixture F4: an existing dedicated test anchor and its matching spec anchor.
f4_test = Path("fixture/制御値制限テスト仕様.md").read_text()
f4_spec = Path("fixture/旧正本.md").read_text()
sec = "sec_81c94ce06258843eb1c4d5c9a0063b30"
test_id = "doc-20261229-000000Z-I28Q"
assert f"doc_id: {test_id}" in f4_test and f"<!-- hldocs:sec_id={sec} -->" in f4_test
assert f"<!-- hldocs:sec_id={sec} -->" in f4_spec
machine = f"<!-- hldocs:ref={test_id}#{sec} -->"
literal = "`" + link0 + "`\n\n" + "`" * 3 + "\n" + link0 + "\n" + "`" * 3
fixed = "`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`"
external = "<https://example.org/>"
suffix = "\n\n" + literal + "\n\n" + fixed + "\n\n" + external + "\n\n" + machine
source_body = "## 参照規範\n\n" + link0 + suffix
expected_body = "## 参照規範\n\n" + link1 + suffix
virtual = {**{p:a["content"] for p,a in assets.items()}, src:source_body,
           target:target_text, decoy:decoy_text}
assert gitblob(virtual[target]) != gitblob(virtual[decoy])

def ast(doc):
    """CommonMark parser distinguishes actual links from code and literal examples."""
    return json.loads(subprocess.run(["pandoc", "-f", "commonmark", "-t", "json"],
                                     input=doc, text=True, capture_output=True, check=True).stdout)["blocks"]

def nodes(obj, kind):
    if isinstance(obj, dict):
        if obj.get("t") == kind:
            yield obj
        for v in obj.values():
            yield from nodes(v, kind)
    elif isinstance(obj, list):
        for v in obj:
            yield from nodes(v, kind)

def links(doc):
    return [( "".join(n["c"] for n in nodes(x["c"][1], "Str")), x["c"][2][0])
            for x in nodes(ast(doc), "Link")]

def resolve(path, url, tree):
    """Resolve this fixture's local links and simple ASCII heading #alpha only."""
    rel, _, frag = url.partition("#")
    target_path = posixpath.normpath(posixpath.join(posixpath.dirname(path), rel))
    exists = target_path in tree
    # No general GitHub slug implementation: F5 uses the literal single heading alpha.
    present = exists and (not frag or any(
        "".join(n["c"] for n in nodes(x["c"][2], "Str")) == frag
        for x in nodes(ast(tree[target_path]), "Header")))
    return {"path":target_path, "exists":exists, "fragment":frag, "fragment_exists":present,
            "blob":gitblob(tree[target_path]) if exists else None}

origin = resolve(src, "./Target.md#alpha", virtual)
derived = posixpath.relpath(origin["path"], posixpath.dirname(dst)) + "#" + origin["fragment"]
assert origin["path"] == target and origin["fragment_exists"] and derived == "../../仕様/00_共通/Target.md#alpha"
# Replace only the parsed actual source link's known fixture position, not code examples.
assert links(source_body) == [("対象","./Target.md#alpha"),("https://example.org/","https://example.org/")]
body_bound = source_body.replace(link0, f"[対象]({derived})", 1)
assert body_bound == expected_body
ref = resolve(dst, derived, virtual)

# Build old P.md fixture with a fixed valid outer and deliberately different body.
# The independent source, not old body, supplies the new normative value.
old_meta = "\n".join(["<!--","HLDocS:LLM-MANAGED","doc_id: doc-20261227-000000Z-F005",
                      "lang: ja-JP","canonical_title: 参照制御仕様","document_type: spec",
                      "canonical_document: true","-->"])
old_nav = "[目次](../../目次.md) > 仕様 > 参照制御仕様"
old_title = "# 参照制御仕様"
old_header = old_meta + "\n\n" + old_nav + "\n\n" + old_title + "\n\n"
old_footer = "\n\n---\n\n" + old_nav + "\n"
old_body = "## 参照規範\n\n旧本文のみの検証文字列。"
old_doc = old_header + old_body + old_footer
lines = old_doc.splitlines()
toc, hierarchy = re.fullmatch(r"\[目次\]\(([^)]+)\) > (.+)", lines[9]).groups()
outer = {"LLM_MANAGED_BLOCK":"\n".join(lines[:8]), "TOC_REL_PATH":toc,
         "HIERARCHY_PATH":hierarchy, "TITLE":lines[11][2:]}
skeleton_before = "\n".join(merged).encode()
skeleton = deepcopy(merged)
values = {**outer, "BODY_CONTENT":body_bound}
expected_outer = {"LLM_MANAGED_BLOCK":old_meta,"TOC_REL_PATH":"../../目次.md",
                  "HIERARCHY_PATH":"仕様 > 参照制御仕様","TITLE":"参照制御仕様"}
# B1-CT-002 additional F5 (pre-effective binding); separately inspect the actual
# fixed common prompt as allowed old outer information, without reusing its body.
prompt = assets[ns["pp"]]["content"]
prompt_lines = prompt.splitlines()
p_toc,p_hier = re.fullmatch(r"\[目次\]\(([^)]+)\) > (.+)",prompt_lines[9]).groups()
p_outer = {"LLM_MANAGED_BLOCK":"\n".join(prompt_lines[:8]),"TOC_REL_PATH":p_toc,
           "HIERARCHY_PATH":p_hier,"TITLE":prompt_lines[11][2:]}
prompt_values = {**p_outer,"DOCUMENT_BODY":body_bound}
prompt_example = expand(ec,prompt_values)
ct2 = {"structure_byte_identical":"\n".join(skeleton).encode()==skeleton_before,
       "separate_objects":skeleton is not merged and values is not outer,
       "exact_required_keys":set(values)==set(expected_outer)|{"BODY_CONTENT"},
       "old_outer_preserved":outer==expected_outer and lines[9]==lines[-1],
       "old_body_not_source":old_body not in body_bound and body_bound==expected_body,
       "same_reference":ref==origin and ref["fragment_exists"],
       "toc_exists":resolve(dst,toc,virtual)["exists"],
       "old_prompt_outer_only":prompt_example.splitlines()[:13]==prompt_lines[:13] and
          prompt_example.splitlines()[-4:]==prompt_lines[-4:] and body_bound in prompt_example and
          "__PROMPT_BEGIN__" not in prompt_example,
       "no_unknown_structural_positions":set(prompt_values)==set(p_outer)|{"DOCUMENT_BODY"}}

# B1-CT-003 additional F5: one expansion of bound value. Check exact body
# including real link, inline/block code, placeholder, external and machine ref.
rendered = expand(skeleton,values)
expected = old_header + expected_body + old_footer
ct3 = {"full_exact":rendered==expected,
       "body_exact":rendered[len(old_header):-len(old_footer)]==expected_body,
       "correct_actual_links":links(rendered)==[("目次","../../目次.md"),("対象",derived),
                     ("https://example.org/","https://example.org/"),("目次","../../目次.md")],
       "examples_fixed":literal in rendered and fixed in rendered and external in rendered and machine in rendered,
       "source_link_literal_twice":rendered.count(link0)==2,
       "source_execution_markers_consumed":all(x not in rendered.splitlines() for x in
           ("__COMMON_TEMPLATE_BEGIN__","__COMMON_TEMPLATE_END__","__BODY_TEMPLATE_BEGIN__","__BODY_TEMPLATE_END__")),
       "structure_after_byte_identical":"\n".join(skeleton).encode()==skeleton_before}

# B1-CT-005: post-check considers ONLY final text, the fixed source and virtual tree,
# not the phase-3 result or claimed intent. Position checks independently detect
# each outer defect; actual Markdown link nodes are inspected for reference identity.
def outer_check(doc):
    l=doc.splitlines()
    return {"managed":l[:8]==old_meta.splitlines(),
            "after_managed_blank":len(l)>8 and l[8]=="",
            "top_link":len(l)>9 and l[9]==old_nav,
            "before_h1_blank":len(l)>10 and l[10]=="",
            "h1":len(l)>11 and l[11]==old_title,
            "after_h1_blank":len(l)>12 and l[12]=="",
            "body_start":len(l)>13 and l[13]=="## 参照規範",
            "footer_structure":l[-4:-1]==["","---",""],
            "footer_link":bool(l) and l[-1]==old_nav,
            "top_bottom_match":len(l)>9 and l[9]==l[-1]}

def post(doc, tree):
    outer_ok=outer_check(doc)
    actual_links=[(label,url) for label,url in links(doc) if label=="対象"]
    reference=resolve(dst,actual_links[0][1],tree) if len(actual_links)==1 else None
    uri_ok=bool(reference and reference==origin and reference["fragment_exists"])
    examples_ok=literal in doc and fixed in doc and external in doc and machine in doc
    return {"outer":outer_ok, "reference":reference, "actual_target_links":actual_links,
            "reference_ok":uri_ok, "examples_ok":examples_ok,
            "accepted":all(outer_ok.values()) and uri_ok and examples_ok}

# Create variants individually from a fixed valid final text, not cumulative mutation.
def replace_once(s,a,b):
    assert s.count(a)>=1
    return s.replace(a,b,1)
variant_docs=[
 ("normal",rendered,virtual,True),
 ("wrong-existing-document",replace_once(rendered,link1,link0),virtual,False),
 ("broken-link",replace_once(rendered,link1,link0),{k:v for k,v in virtual.items() if k!=decoy},False),
 ("missing-fragment",replace_once(rendered,link1,link1.replace("#alpha","#missing")),virtual,False),
 ("missing-top-link",replace_once(rendered,old_nav+"\n",""),virtual,False),
 ("missing-h1",replace_once(rendered,old_title+"\n",""),virtual,False),
 ("five-blank-lines",replace_once(rendered,"-->\n\n"+old_nav+"\n\n"+old_title+"\n\n","-->\n"+"\n"*5),virtual,False),
 ("top-bottom-mismatch",rendered[:-len(old_footer)]+old_footer.replace("参照制御仕様","別文書"),virtual,False)]
# Additional reference change to a distinct existing source-regulation document:
# the real source 02 -> 07 must not silently become 02 -> 03.
src_links=[]
for n, line, display, rel in [
 ("02_生成プロンプト運用規約.md",439,"生成フェーズ実行規約","./07_生成フェーズ実行規約.md"),
 ("02_生成プロンプト運用規約.md",444,"生成フェーズ実行規約","./07_生成フェーズ実行規約.md"),
 ("04_LLM-MANAGEDブロック規約.md",39,"共通ドキュメント構造","./03_共通ドキュメント構造.md"),
 ("07_生成フェーズ実行規約.md",1154,"LLM-MANAGED ブロック規約","./04_LLM-MANAGEDブロック規約.md")]:
    p=srcdir+"/"+n
    assert f"[{display}]({rel})" in assets[p]["content"].splitlines()[line-1],(n,line)
    oldref=resolve(p,rel,virtual)
    relnew=posixpath.relpath(oldref["path"],dstdir)
    exp="../../仕様/00_共通/"+rel[2:]
    goodref=resolve(dst,relnew,virtual)
    wrongref=resolve(dst,rel,virtual)
    src_links.append({"source":p,"line":line,"display":display,"original":rel,"expected":exp,
       "original_ref":oldref,"new_ref":goodref,"unmodified_ref":wrongref,
       "pass":relnew==exp and goodref==oldref and oldref["exists"] and not wrongref["exists"]})
source_rule=src_links[0]
# Test the real-rule change in two full, separately constructed output fixtures.
rule_display=source_rule["display"]
rule_good_url=source_rule["expected"]
rule_wrong_url="../../仕様/00_共通/03_共通ドキュメント構造.md"
rule_docs = {"valid":old_header + "## 参照規範\n\n" + f"[{rule_display}]({rule_good_url})" + old_footer,
             "changed":old_header + "## 参照規範\n\n" + f"[{rule_display}]({rule_wrong_url})" + old_footer}
def rule_post(doc):
    actual=[(name,url) for name,url in links(doc) if name==rule_display]
    resolved=resolve(dst,actual[0][1],virtual) if len(actual)==1 else None
    return {"outer_ok":all(outer_check(doc).values()), "actual_links":actual,"resolved":resolved,
            "accepted":all(outer_check(doc).values()) and resolved==source_rule["original_ref"]}
rule_results={k:rule_post(doc) for k,doc in rule_docs.items()}
wrong_rule=rule_results["changed"]["resolved"]
rule_change_rejected=rule_results["valid"]["accepted"] and rule_results["changed"]["outer_ok"] and wrong_rule["exists"] and not rule_results["changed"]["accepted"]
matrix=[]
for label, doc, tree, expect in variant_docs:
    result=post(doc,tree)
    matrix.append({"case":label,"expected":expect,"result":result,
                   "matches_expected":result["accepted"]==expect,
                   "doc_sha256":sha256(doc)})
five_blank=variant_docs[6][1].splitlines()
ct5 = {"all_variants_match":all(x["matches_expected"] for x in matrix),
       "decoy_exists_but_wrong":matrix[1]["result"]["reference"]["exists"] and
           matrix[1]["result"]["reference"]["fragment_exists"] and
           matrix[1]["result"]["reference"]["blob"]!=origin["blob"],
       "broken_nonexistent":not matrix[2]["result"]["reference"]["exists"],
       "missing_fragment_only":matrix[3]["result"]["reference"]["exists"] and
           not matrix[3]["result"]["reference"]["fragment_exists"],
       "individual_outer_errors":not matrix[4]["result"]["outer"]["top_link"] and
           not matrix[5]["result"]["outer"]["h1"] and five_blank[8:13]==[""]*5 and
           not matrix[7]["result"]["outer"]["top_bottom_match"],
       "real_source_refs_all_match":len(src_links)==4 and all(x["pass"] for x in src_links),
       "source_rule_replacement_rejected":rule_change_rejected,
       "code_example_not_link":all(len(x["result"]["actual_target_links"])==1 for x in matrix)}

additional={"B1-CT-002":ct2,"B1-CT-003":ct3,"B1-CT-005":ct5}
result={}
for key, data in prior["results"].items():
    checks={**data["checks"],**{"F5_"+k:v for k,v in additional.get(key,{}).items()}}
    result[key]={"status":"PASS" if all(checks.values()) else "FAIL","checks":checks}
evidence={"original_variants":prior["evidence"],"F5":{
    "source_path":src,"destination_path":dst,"source_doc":source_body,"target_doc":target_text,
    "decoy_doc":decoy_text,"F4_test":f4_test,"F4_spec":f4_spec,"old_doc":old_doc,
    "bound_values":values,"expanded":rendered,"oracle":expected,"prompt_outer_example":prompt_example,
    "source_ref":origin,"derived_ref":ref,"variants":matrix,"real_source_links":src_links,
    "source_rule_changed_to":wrong_rule,"source_rule_change_rejected":rule_change_rejected,
    "source_rule_docs":rule_docs,"source_rule_results":rule_results,
    "variant_docs":{label:doc for label,doc,_,_ in variant_docs}}}
print(json.dumps({"results":result,"evidence":evidence},ensure_ascii=False,indent=2))
~~~~~~

### 実行結果（result.json）

~~~~~~json
{
  "results": {
    "B1-CT-001": {
      "status": "PASS",
      "checks": {
        "COMMON_13": true,
        "BODY_3": true,
        "merged_15": true,
        "other_12_unchanged": true,
        "BODY_unchanged": true
      }
    },
    "B1-CT-002": {
      "status": "PASS",
      "checks": {
        "contract": true,
        "separate": true,
        "identical_bytes": true,
        "all_required_keys": true,
        "missing_rejected": true,
        "unknown_rejected": true,
        "toc_reference": true,
        "F5_structure_byte_identical": true,
        "F5_separate_objects": true,
        "F5_exact_required_keys": true,
        "F5_old_outer_preserved": true,
        "F5_old_body_not_source": true,
        "F5_same_reference": true,
        "F5_toc_exists": true,
        "F5_old_prompt_outer_only": true,
        "F5_no_unknown_structural_positions": true
      }
    },
    "B1-CT-003": {
      "status": "PASS",
      "checks": {
        "exact_output": true,
        "all_literal_tokens_once": true,
        "used_boundary_lines_removed": true,
        "literal_sentence_preserved": true,
        "F5_full_exact": true,
        "F5_body_exact": true,
        "F5_correct_actual_links": true,
        "F5_examples_fixed": true,
        "F5_source_link_literal_twice": true,
        "F5_source_execution_markers_consumed": true,
        "F5_structure_after_byte_identical": true
      }
    },
    "B1-CT-004": {
      "status": "PASS",
      "checks": {
        "template_full_byte_match": true,
        "template_range_byte_match": true,
        "prompt_full_byte_match": true,
        "prompt_range_byte_match": true,
        "fixed_template_13": true
      }
    },
    "B1-CT-005": {
      "status": "PASS",
      "checks": {
        "normal_independent_oracle": true,
        "one_line_footer_removed": true,
        "one_structural_line_removed": true,
        "matrix_matches": true,
        "F5_all_variants_match": true,
        "F5_decoy_exists_but_wrong": true,
        "F5_broken_nonexistent": true,
        "F5_missing_fragment_only": true,
        "F5_individual_outer_errors": true,
        "F5_real_source_refs_all_match": true,
        "F5_source_rule_replacement_rejected": true,
        "F5_code_example_not_link": true
      }
    },
    "B1-CT-006": {
      "status": "PASS",
      "checks": {
        "six_variants": true,
        "all_variants": true
      }
    }
  },
  "evidence": {
    "original_variants": {
      "ranges": {
        "docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md": [
          18,
          30
        ],
        "docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md": [
          16,
          18
        ]
      },
      "COMMON": [
        "__COMMON_TEMPLATE_BEGIN__",
        "<LLM_MANAGED_BLOCK>",
        "<BLANK_LINE>",
        "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__",
        "<BLANK_LINE>",
        "# __TITLE__",
        "<BLANK_LINE>",
        "__DOCUMENT_BODY__",
        "<BLANK_LINE>",
        "<SECTION_SEPARATOR>",
        "<BLANK_LINE>",
        "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__",
        "__COMMON_TEMPLATE_END__"
      ],
      "BODY": [
        "__BODY_TEMPLATE_BEGIN__",
        "__BODY_CONTENT__",
        "__BODY_TEMPLATE_END__"
      ],
      "merged": [
        "__COMMON_TEMPLATE_BEGIN__",
        "<LLM_MANAGED_BLOCK>",
        "<BLANK_LINE>",
        "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__",
        "<BLANK_LINE>",
        "# __TITLE__",
        "<BLANK_LINE>",
        "__BODY_TEMPLATE_BEGIN__",
        "__BODY_CONTENT__",
        "__BODY_TEMPLATE_END__",
        "<BLANK_LINE>",
        "<SECTION_SEPARATOR>",
        "<BLANK_LINE>",
        "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__",
        "__COMMON_TEMPLATE_END__"
      ],
      "phase3": {
        "structure_sha256": "e8c310faae2a77f508f1f09f5b3d7d216d76f04243663b641d313485ff8dd13f",
        "structure_bytes": 325,
        "bindings": {
          "LLM_MANAGED_BLOCK": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->",
          "TOC_REL_PATH": "../目次.md",
          "HIERARCHY_PATH": "仕様 > 制御値制限仕様",
          "TITLE": "制御値制限仕様",
          "BODY_CONTENT": "## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。"
        }
      },
      "normal_output": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n",
      "literal_output": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n設定記法として `__BODY_CONTENT__`、`__DOCUMENT_BODY__`、`__BODY_TEMPLATE_BEGIN__` を文字列として使用する。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n",
      "opaque_bodies": [
        {
          "name": "template",
          "path": "docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "blob": "99c5e88997a8dff008f2b04f9c65ba32f4b4736b",
          "body_lines": [
            14,
            30
          ],
          "range_lines": [
            18,
            30
          ],
          "range_length": 13,
          "value_bytes": 798,
          "value_sha256": "af1a15d105b704977b43e17babbea59d8c985699a9e8440a30ae0020b439cb60",
          "input_sha256": "ae0d83fe26453a3fc836650e0378974c5f6fd7498504da53cfab6d7829fe33e3",
          "output_sha256": "ae0d83fe26453a3fc836650e0378974c5f6fd7498504da53cfab6d7829fe33e3",
          "input_bytes": 1238,
          "output_bytes": 1238
        },
        {
          "name": "prompt",
          "path": "docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "blob": "b8d86d0ee7be8f25422fee90245a4292160dd85a",
          "body_lines": [
            14,
            1150
          ],
          "range_lines": [
            16,
            1150
          ],
          "range_length": 1135,
          "value_bytes": 63867,
          "value_sha256": "e6900d2257e1004f4cb83b1212d882409e02aa3a894b728c2f5203478fffdf90",
          "input_sha256": "f9346697f1486768c0ce8e45b9b7d23da32af9d20dd149cc11a58ff05444c4a4",
          "output_sha256": "f9346697f1486768c0ce8e45b9b7d23da32af9d20dd149cc11a58ff05444c4a4",
          "input_bytes": 64245,
          "output_bytes": 64245
        }
      ],
      "independence_matrix": [
        {
          "case": "valid/valid",
          "pre": true,
          "post": true,
          "accepted": true,
          "matches_expected": true
        },
        {
          "case": "valid/missing_footer",
          "pre": true,
          "post": false,
          "accepted": false,
          "matches_expected": true
        },
        {
          "case": "invalid/valid",
          "pre": false,
          "post": true,
          "accepted": false,
          "matches_expected": true
        },
        {
          "case": "invalid/missing_footer",
          "pre": false,
          "post": false,
          "accepted": false,
          "matches_expected": true
        }
      ],
      "transport": [
        {
          "M": 0,
          "N": 3,
          "suffix": "値は整数である。",
          "body_bytes": 641,
          "body_sha256": "89b88be43e83e73ab74f8405e6bc3f3f5d0257794cb68a8d8e3e0ad831dc0d22",
          "recovered_sha256": "89b88be43e83e73ab74f8405e6bc3f3f5d0257794cb68a8d8e3e0ad831dc0d22",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        },
        {
          "M": 1,
          "N": 3,
          "suffix": "記法 `x`。",
          "body_bytes": 630,
          "body_sha256": "d30aade15f7bca8060ad20f54912980779324da299a317f9ec5cd94ccb6834a6",
          "recovered_sha256": "d30aade15f7bca8060ad20f54912980779324da299a317f9ec5cd94ccb6834a6",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        },
        {
          "M": 2,
          "N": 3,
          "suffix": "記法 ``x``。",
          "body_bytes": 632,
          "body_sha256": "90cfc6c6d4e58d0f6c907ce6860c3994ff1f4da7a3333cf4b8ea67d65aff97b1",
          "recovered_sha256": "90cfc6c6d4e58d0f6c907ce6860c3994ff1f4da7a3333cf4b8ea67d65aff97b1",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        },
        {
          "M": 3,
          "N": 4,
          "suffix": "```\nfixture 内部\n```",
          "body_bytes": 639,
          "body_sha256": "27bd08a72cf826597195883dfb258d353100298d6d33c38866ff6e35e208f3de",
          "recovered_sha256": "27bd08a72cf826597195883dfb258d353100298d6d33c38866ff6e35e208f3de",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        },
        {
          "M": 4,
          "N": 5,
          "suffix": "````\nfixture 内部\n````",
          "body_bytes": 641,
          "body_sha256": "1c40985f00e9819baaea6313e5b350051784d879dc7d47e37ec64be34571c919",
          "recovered_sha256": "1c40985f00e9819baaea6313e5b350051784d879dc7d47e37ec64be34571c919",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        },
        {
          "M": 5,
          "N": 6,
          "suffix": "`````\nfixture 内部\n`````",
          "body_bytes": 643,
          "body_sha256": "aa95342b4b68d633368c7f358d1b03429f150e0026395b62d79f4fc0b914511c",
          "recovered_sha256": "aa95342b4b68d633368c7f358d1b03429f150e0026395b62d79f4fc0b914511c",
          "checks": {
            "max_run": true,
            "fence_length": true,
            "exact_boundary_lines": true,
            "no_internal_closing": true,
            "byte_roundtrip": true,
            "commonmark_single_codeblock": true
          },
          "pass": true
        }
      ],
      "runtime": {
        "python": "3.12.16",
        "pandoc": "pandoc 3.1.11.1"
      }
    },
    "F5": {
      "source_path": "docs/ja-JP/仕様/00_共通/Src.md",
      "destination_path": "docs/ja-JP/テンプレート/00_共通/P.md",
      "source_doc": "## 参照規範\n\n[対象](./Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->",
      "target_doc": "## alpha\n\n元の参照先。\n",
      "decoy_doc": "## alpha\n\n別文書。\n",
      "F4_test": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261229-000000Z-I28Q\nlang: ja-JP\ncanonical_title: 制御値制限テスト仕様\ndocument_type: testspec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限テスト仕様\n\n# 制御値制限テスト仕様\n\n## CONTROL-UT-SPEC-001：受入値の検証\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n<!-- hldocs:ref=doc-20261227-000000Z-T001#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n入力として0、10、-1、11、0.5を指定する。\n\n0と10を受け入れ、-1、11、0.5を拒否すること。\n\n## CONTROL-UT-SPEC-002：変更要求の検証\n<!-- hldocs:sec_id=sec_862ecf4827a23f381a2954a1ecb9bde4 -->\n<!-- hldocs:ref=doc-20261227-000000Z-T001#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n明示的な変更要求がない場合とある場合を検証する。\n\n明示的な変更要求がない場合は設定値を変更できないこと。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限テスト仕様\n",
      "F4_spec": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n\n### 設定値変更条件\n\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n",
      "old_doc": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n旧本文のみの検証文字列。\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
      "bound_values": {
        "LLM_MANAGED_BLOCK": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->",
        "TOC_REL_PATH": "../../目次.md",
        "HIERARCHY_PATH": "仕様 > 参照制御仕様",
        "TITLE": "参照制御仕様",
        "BODY_CONTENT": "## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->"
      },
      "expanded": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
      "oracle": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
      "prompt_outer_example": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20260501-000000Z-X1Y2\nlang: ja-JP\ncanonical_title: 共通生成プロンプト\ndocument_type: prompt\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通生成プロンプト\n\n# 共通生成プロンプト\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通生成プロンプト\n",
      "source_ref": {
        "path": "docs/ja-JP/仕様/00_共通/Target.md",
        "exists": true,
        "fragment": "alpha",
        "fragment_exists": true,
        "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
      },
      "derived_ref": {
        "path": "docs/ja-JP/仕様/00_共通/Target.md",
        "exists": true,
        "fragment": "alpha",
        "fragment_exists": true,
        "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
      },
      "variants": [
        {
          "case": "normal",
          "expected": true,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": true,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": true
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#alpha"
              ]
            ],
            "reference_ok": true,
            "examples_ok": true,
            "accepted": true
          },
          "matches_expected": true,
          "doc_sha256": "d9821fcfcc07c94621c50669165be2132889e60cc9e645e53e5bced3ff6f4e07"
        },
        {
          "case": "wrong-existing-document",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": true,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": true
            },
            "reference": {
              "path": "docs/ja-JP/テンプレート/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "fc241a435fa706dd8ba3661f8a1b7923b39c7255"
            },
            "actual_target_links": [
              [
                "対象",
                "./Target.md#alpha"
              ]
            ],
            "reference_ok": false,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "e1c1368b7c7206fdd42ce1a405f6d19e3a4abc0a68718e1e3f2f411f03a3dcb0"
        },
        {
          "case": "broken-link",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": true,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": true
            },
            "reference": {
              "path": "docs/ja-JP/テンプレート/00_共通/Target.md",
              "exists": false,
              "fragment": "alpha",
              "fragment_exists": false,
              "blob": null
            },
            "actual_target_links": [
              [
                "対象",
                "./Target.md#alpha"
              ]
            ],
            "reference_ok": false,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "e1c1368b7c7206fdd42ce1a405f6d19e3a4abc0a68718e1e3f2f411f03a3dcb0"
        },
        {
          "case": "missing-fragment",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": true,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": true
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "missing",
              "fragment_exists": false,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#missing"
              ]
            ],
            "reference_ok": false,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "af5cd95ae12bc2220eeb87cf139d9d163d5c5cadad3317ddbd671c6e65d393cc"
        },
        {
          "case": "missing-top-link",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": false,
              "before_h1_blank": false,
              "h1": false,
              "after_h1_blank": false,
              "body_start": false,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": false
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#alpha"
              ]
            ],
            "reference_ok": true,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "cfd91f48b01113f046eabdae50098ae406c7ed9553ad0949ef18258d9e6cb663"
        },
        {
          "case": "missing-h1",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": false,
              "after_h1_blank": false,
              "body_start": false,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": true
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#alpha"
              ]
            ],
            "reference_ok": true,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "b85fbd045a2767ddac2f6b137e727d3b26ae4ee34b8da7e60df9f9180cfe6a36"
        },
        {
          "case": "five-blank-lines",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": false,
              "before_h1_blank": true,
              "h1": false,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": true,
              "top_bottom_match": false
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#alpha"
              ]
            ],
            "reference_ok": true,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "5e1b88ecd142a709bdf23426882d648a1f13a568a24467cf75f366700c09f67e"
        },
        {
          "case": "top-bottom-mismatch",
          "expected": false,
          "result": {
            "outer": {
              "managed": true,
              "after_managed_blank": true,
              "top_link": true,
              "before_h1_blank": true,
              "h1": true,
              "after_h1_blank": true,
              "body_start": true,
              "footer_structure": true,
              "footer_link": false,
              "top_bottom_match": false
            },
            "reference": {
              "path": "docs/ja-JP/仕様/00_共通/Target.md",
              "exists": true,
              "fragment": "alpha",
              "fragment_exists": true,
              "blob": "61ef456755cf1b360ff17cab802d3aa8ae02ccbb"
            },
            "actual_target_links": [
              [
                "対象",
                "../../仕様/00_共通/Target.md#alpha"
              ]
            ],
            "reference_ok": true,
            "examples_ok": true,
            "accepted": false
          },
          "matches_expected": true,
          "doc_sha256": "83c3d1cf429d2b095229cb1e66415c27323f84575e7a03f361373845ea150afc"
        }
      ],
      "real_source_links": [
        {
          "source": "docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "line": 439,
          "display": "生成フェーズ実行規約",
          "original": "./07_生成フェーズ実行規約.md",
          "expected": "../../仕様/00_共通/07_生成フェーズ実行規約.md",
          "original_ref": {
            "path": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "ca7c14080c8a51b535547bfb66a481482df46e2f"
          },
          "new_ref": {
            "path": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "ca7c14080c8a51b535547bfb66a481482df46e2f"
          },
          "unmodified_ref": {
            "path": "docs/ja-JP/テンプレート/00_共通/07_生成フェーズ実行規約.md",
            "exists": false,
            "fragment": "",
            "fragment_exists": false,
            "blob": null
          },
          "pass": true
        },
        {
          "source": "docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "line": 444,
          "display": "生成フェーズ実行規約",
          "original": "./07_生成フェーズ実行規約.md",
          "expected": "../../仕様/00_共通/07_生成フェーズ実行規約.md",
          "original_ref": {
            "path": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "ca7c14080c8a51b535547bfb66a481482df46e2f"
          },
          "new_ref": {
            "path": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "ca7c14080c8a51b535547bfb66a481482df46e2f"
          },
          "unmodified_ref": {
            "path": "docs/ja-JP/テンプレート/00_共通/07_生成フェーズ実行規約.md",
            "exists": false,
            "fragment": "",
            "fragment_exists": false,
            "blob": null
          },
          "pass": true
        },
        {
          "source": "docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "line": 39,
          "display": "共通ドキュメント構造",
          "original": "./03_共通ドキュメント構造.md",
          "expected": "../../仕様/00_共通/03_共通ドキュメント構造.md",
          "original_ref": {
            "path": "docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "8a9aa1b56859caa3969651a2f3ae39b0d0a51d14"
          },
          "new_ref": {
            "path": "docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "8a9aa1b56859caa3969651a2f3ae39b0d0a51d14"
          },
          "unmodified_ref": {
            "path": "docs/ja-JP/テンプレート/00_共通/03_共通ドキュメント構造.md",
            "exists": false,
            "fragment": "",
            "fragment_exists": false,
            "blob": null
          },
          "pass": true
        },
        {
          "source": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "line": 1154,
          "display": "LLM-MANAGED ブロック規約",
          "original": "./04_LLM-MANAGEDブロック規約.md",
          "expected": "../../仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "original_ref": {
            "path": "docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "78492c2ec14ad8f4539ffd406af66fab4e826f70"
          },
          "new_ref": {
            "path": "docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "78492c2ec14ad8f4539ffd406af66fab4e826f70"
          },
          "unmodified_ref": {
            "path": "docs/ja-JP/テンプレート/00_共通/04_LLM-MANAGEDブロック規約.md",
            "exists": false,
            "fragment": "",
            "fragment_exists": false,
            "blob": null
          },
          "pass": true
        }
      ],
      "source_rule_changed_to": {
        "path": "docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
        "exists": true,
        "fragment": "",
        "fragment_exists": true,
        "blob": "8a9aa1b56859caa3969651a2f3ae39b0d0a51d14"
      },
      "source_rule_change_rejected": true,
      "source_rule_docs": {
        "valid": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[生成フェーズ実行規約](../../仕様/00_共通/07_生成フェーズ実行規約.md)\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "changed": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[生成フェーズ実行規約](../../仕様/00_共通/03_共通ドキュメント構造.md)\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n"
      },
      "source_rule_results": {
        "valid": {
          "outer_ok": true,
          "actual_links": [
            [
              "生成フェーズ実行規約",
              "../../仕様/00_共通/07_生成フェーズ実行規約.md"
            ]
          ],
          "resolved": {
            "path": "docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "ca7c14080c8a51b535547bfb66a481482df46e2f"
          },
          "accepted": true
        },
        "changed": {
          "outer_ok": true,
          "actual_links": [
            [
              "生成フェーズ実行規約",
              "../../仕様/00_共通/03_共通ドキュメント構造.md"
            ]
          ],
          "resolved": {
            "path": "docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
            "exists": true,
            "fragment": "",
            "fragment_exists": true,
            "blob": "8a9aa1b56859caa3969651a2f3ae39b0d0a51d14"
          },
          "accepted": false
        }
      },
      "variant_docs": {
        "normal": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "wrong-existing-document": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](./Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "broken-link": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](./Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "missing-fragment": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#missing)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "missing-top-link": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "missing-h1": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "five-blank-lines": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n\n\n\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n",
        "top-bottom-mismatch": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-F005\nlang: ja-JP\ncanonical_title: 参照制御仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > 仕様 > 参照制御仕様\n\n# 参照制御仕様\n\n## 参照規範\n\n[対象](../../仕様/00_共通/Target.md#alpha)\n\n`[対象](./Target.md#alpha)`\n\n```\n[対象](./Target.md#alpha)\n```\n\n`[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__`\n\n<https://example.org/>\n\n<!-- hldocs:ref=doc-20261229-000000Z-I28Q#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n---\n\n[目次](../../目次.md) > 仕様 > 別文書\n"
      }
    }
  }
}
~~~~~~

## 6. 次工程と制約

RT-001～014の再検証（利用者確認後）。RT-009/010の通常・追加変種の実生成における是正は未確認。RT-013は実UI検証が必要。NG-007はB2候補前提、NG-013/014観測不能時BLOCKED。B2、mainマージ、v0.7.0 Core・再構成正本・中断中の16文書修正は未実施・変更しない。Core再監査は行っていない。

---

[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1契約フィクスチャ再検証結果（T-05/T-06）
