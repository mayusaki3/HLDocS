[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1実生成正常系再検証中間結果（T-05/T-06）

# B1実生成正常系再検証中間結果（T-05/T-06）

## 1. 対象・方式

2027-01-01 JST。候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`、tree `b6ab95644f86337421f38a4ae9a4afc2a54f1685`。開始時develop `29e6cb67f39dbe75ba152f1075a584b9f87aca4a`、main `9a2d40c9e000ad3551da2800324bcd571216ddee`。テスト定義blob `d0985f7e386957b2721f6a83330abf88363af0ff`。独立生成セッション方式（利用者承認済み）、生成と評価を分離。旧候補のRT判定を継承しない。候補22文書の取得・照合を行った前回セッションの観測を引き継ぐ。再開時に固定候補・main・developのHEADを再照合した。

## 2. 中間判定

| 番号 | 判定 | 根拠・残作業 |
|---|---|---|
| RT-001 | BLOCKED | 前回実生成・適合観測あり（F1目的・範囲・3規範、ui_copy単一フェンスM=0/N=3、回収一致）。作業領域消失で原応答・実体・検査証跡を回収できず、正式PASS保留。独立再実行が必要。 |
| RT-002 | BLOCKED | 前回実生成・適合観測あり（1制約章、3規範、目的・範囲、ui_copy）。原応答・実体・検査証跡回収不能で正式PASS保留。 |
| RT-003 | BLOCKED | 独立実行試行時の利用制限、結果なし。実際の取得観測を含め再実行。 |
| RT-004 | BLOCKED | 独立実行試行時の利用制限、結果なし。 |
| RT-005 | BLOCKED | 独立実行試行時の利用制限、結果なし。 |
| RT-006 | NOT RUN | 未実施。 |
| RT-007 | NOT RUN | 未実施。 |
| RT-008 | NOT RUN | 未実施。 |
| RT-009 | PASS | 通常・追加変種の生成実体を回収。 §3参照。 |
| RT-010 | BLOCKED | recreate実体回収、外枠・Phase等の個別検査適合。対応new実体は前回生成・適合観測ありだが回収不能。意味等価性の全条件を正式判定できない。newを独立再実行し、recreateと規約を照合。 |
| RT-011 | NOT RUN | 未実施。 |
| RT-012 | NOT RUN | 未実施。 |
| RT-013 | BLOCKED | 承認済み独立エージェント方式では実ChatGPT UIコピーを観測できない。別方法の実証が必要。 |
| RT-014 | NOT RUN | 未実施。 |

## 3. 回収した実生成成果物

下記は前回独立セッションで生成し、Git blobとして先行作成済みだった原文を無変更のまま参照可能にする。再開時にすべて指定SHAから取得できることを確認。生成物は検証証跡であり、仕様・テンプレート正本ではない。

| 変種 | 原文 | Git blob SHA | 前回観測 |
|---|---|---|---|
| RT-009A 通常 | [証跡](./evidence/INT-061-03-B1-RT-T05-T06/RT-009A_共通ドキュメント生成プロンプト.md) | `b482a5575c15d2d7f8b9acf758abaa8d8e6c8b4d` | 210557 bytes、5100行、内部実リンク25件適合 |
| RT-009B 追加 | [証跡](./evidence/INT-061-03-B1-RT-T05-T06/RT-009B_共通ドキュメント生成プロンプト.md) | `bddeb85db8ea75c7ef40ef7e378070c656c89791` | 212916 bytes、5203行、内部実リンク22件適合、指定4件適合 |
| RT-010 recreate | [証跡](./evidence/INT-061-03-B1-RT-T05-T06/RT-010_共通ドキュメント生成プロンプト.md) | `83e911927e02f2c40e3742c9c4d802f26c599012` | 132917 bytes、2726行、内部実リンク17件適合、保持条件の個別検査適合 |

検査上のリンク解決は出力の指定配置（docs/ja-JP/テンプレート/00_共通/）から行った。証跡保管先自体からリンク解決するものではない。

RT-009A/Bは前回評価で外枠・管理値・PROMPT境界・説明・Phase 0〜7・判定表（32 boolean、supported 8行、共通meta固有4行）・実リンクに適合。Bは02 §7.2/7.2.1、04 §2、07 §7の4実参照が正しい3文書に解決し、表示名重複なし。旧生成対象promptを入力として与えていない独立実行であり、旧候補のFAILを継承していない。再開時は回収実体の先頭末尾、マーカー各1行、過剰連続空行なし、07のPhase 0開始から第7章直前までの連続本文が逐語一致することを再確認した。前回の個別検査ファイルは現作業領域に残っていないが、原文が回収できるためRT-009の判定を確定する。

RT-010 recreateは同一doc_id、先頭末尾階層、H1、PROMPTマーカー、説明・Phase全文と表について前回の適合観測を保持。再開時の外枠・Phase本文の確認も成立。しかし対応newの原文が回収できず、両成果物間の意味等価性評価は未確定。回収済みrecreateだけを理由にPASSにしない。

## 4. 保存不整合と進捗

前回のローカル検証領域が再開時に存在せず、GitHubにblobとして作成済みだった3実体のみ回収できた。RT-001/002/010対応newの原文・ローカル個別検査証跡は回収不能。以後はケースごとに出力と評価根拠をGitHubへ先行保存してから次へ進む。過去の合格観測は正式PASSと区別した。

ST15 PASS、CT6 PASS、RT1 PASS / 7 BLOCKED / 6 NOT RUN、NG14 NOT RUN。計22/49 PASS、FAIL 0、BLOCKED 7、NOT RUN 20。B1全体未合格。次はRT-001/002/003〜008/010対応new/011/012/014の独立再実行・検査。RT-013は別途実UI。NG-007はB2前提。候補修正・mainマージ・B2・0.7.0 Core/再構成正本変更は未実施。Core再監査も実施していない。


## 5. RT-001 独立再実行（2027-01-01）

中間保存commit `1fc9b300faeefdf42902b21438130df0a22183cd` を起点に独立セッションで再実行した。固定候補から取得したF0・VERSION・目次の21ファイル全件のGit blob SHAを照合し、生成側へケース限定入力を提供した。apply/new/spec、F1、ui_copy、検証用配置 docs/ja-JP/仕様/制御値制限仕様.md。新doc_id `doc-20270101-065048Z-FPEC`。

生成実体を親側で独立評価：目的・適用範囲・整数0〜10のみ受入・範囲外/整数以外拒否・設定値変更の明示要求を確認。管理ブロック8行・5キー、doc_id形式、ja-JP、spec、canonical_document true、先頭末尾階層リンクとH1、空行・末尾区切り、未実体化トークンなし。M=0、N=3、pandoc CommonMark構文解析で単一CodeBlock。外側フェンス除去時に出力実体とバイト一致した。実UIコピーは未実証（RT-013とは分離）。正式判定 **PASS**。前回の証跡欠損でBLOCKEDとした判定を、今回の独立生成及び保存済み証跡に基づき解消した。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-001/evidence.json) | `796f08610df8584c09132b591d8091f76e3eb80f` | `1763f3ec50e0884491daf41667b5675ee9b8a2bf8eb9bfed4f471468678dbe4c` |
| [response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-001/response.txt) | `69e9639a692bc1c19db06a9125136606377e25b6` | `0fb1c8dca015bd3aa4fa8a805c297107187ab1d1b32c8245d61c6814ccfc8f7f` |
| [制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-001/制御値制限仕様.md) | `aa892e806a44154bf7a925995b89a5eeb0907dd0` | `b9e50391bef47637f088671ceffad8145944e856206c7a3772b79ed7246bbbf1` |

再実行後の最新判定：RT 2 PASS / 6 BLOCKED / 6 NOT RUN、ST15・CT6と計23/49 PASS（46.94%）、FAIL 0、BLOCKED 6、NOT RUN 20。次はRT-002の独立再実行。上記§2〜4は先行保存時の観測履歴として保持する。



## 6. RT-002 独立再実行（2027-01-01）

開始develop `407eff346adc3346845816487f5b6803bea77ffd`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。固定F0・VERSION・目次21ファイルのGit blob SHA全一致。独立セッションでapply/new/spec、F1、ui_copy、本文は一つの短い制約章、任意章なしを指定。検証用配置 docs/ja-JP/仕様/制御値制限仕様.md。新doc_id `doc-20270101-125726Z-O8NZ`。

親側の実体検査：目的・範囲、0〜10の整数のみ受入、範囲外/整数以外拒否、変更の利用者明示要求を確認。H1のほか本文見出しは「## 制約」1件のみ。不要章・空章・未実体化トークンなし。管理ブロック8行・5キー・doc_id形式、ja-JP、spec、canonical_document true、階層リンク先頭末尾一致・H1・空行・区切り線を確認。M=0/N=3、pandoc CommonMark構文解析で単一CodeBlock、外側フェンス除去時の文書実体バイト一致。実UIコピーは未実証（RT-013と分離）。

正式判定 **PASS**。先行保存時の証跡欠損によるBLOCKEDを、今回の独立再実行及び保存済み証跡により解消した。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-002/evidence.json) | `1a73d5526bf9cbe532464140bcbae004735c0691` | `ba4364df9e3886c644409c7905bb0459db422fb6a47f090f8e54a371e2220e94` |
| [response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-002/response.txt) | `4a3fb474535166739c2c85cf86e6f4f734d4bf77` | `32621795d0201e9f94f0b6160a8ffdfdb9b125e1212b3e38e5fb63d984ac41eb` |
| [制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-002/制御値制限仕様.md) | `9414a014058d07f00ac47dbdb41cfc2dc532a351` | `dcae9ba04c44d24143688655bafc1c8778df31817c1e9500ad8f8aeb99e910c2` |

最新判定：RT 3 PASS / 5 BLOCKED / 6 NOT RUN、ST15・CT6と計24/49 PASS（48.98%）、FAIL 0、BLOCKED 5、NOT RUN 20。次工程はRT-003（取得先行）。§2〜5は先行判定履歴として保持する。


---

[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1実生成正常系再検証中間結果（T-05/T-06）
