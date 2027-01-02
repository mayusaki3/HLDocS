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



## 7. RT-003 独立再実行（2027-01-02 JST）

開始develop `a67323171467ce0b4d79f995c0b1c8ffd4dc0d5b`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。F0・VERSION・目次21文書のGit blob SHA全一致。初期提示18文書と明示取得先の3文書（spec固有仕様、specテンプレート、spec生成プロンプト）を分離し、独立セッションへapply/new/spec、F1、ui_copyと取得先の場所を提示した。固有3文書の実体は初期提示から除外。親側は監視開始後から生成完了まで取得先の文書を読まず、他ケースを参照させなかった。

親側のLinux inotify観測では、取得先3文書のOPEN、ACCESS、CLOSE_NOWRITEを観測した。出力ディレクトリのCREATE/CLOSE_WRITEも同じ監視プロセスのmonotonic_nsで収集。以下は各取得対象の最初のACCESSと最初の出力作成の実測値（ns、単調時計）。

| 対象 | イベント | monotonic_ns |
|---|---|---:|
| specテンプレート.md | ACCESS | 3631207959592 |
| spec生成プロンプト.md | ACCESS | 3631207990908 |
| 01_spec_仕様.md | ACCESS | 3631208032050 |
| output/response.txt | CREATE | 3742014511947 |

全3件の取得は外部観測可能な最初の出力作成より前。生成側の取得・参照記録とも整合しており、直ちに欠落停止することなく文書生成を完了した。全21文書のGit blob SHAは実行前後で一致。inotifyはファイルアクセスと出力作成の順序の観測であり、アクセスしたプロセスIDや内部推論・生成開始時点を直接観測するものではない。独立セッションと取得先を隔離し、観測中に親側から取得先を読み取らない運用によって実取得を確認した。監視は出力完了後に停止（終了コード130、ログ末尾はevidence.json CLOSE_WRITE）。

出力実体の独立検査：doc_id `doc-20270101-171259Z-4YR4`、目的・範囲・0～10の整数のみ受入・範囲外/整数以外拒否・設定値変更には利用者の明示要求が必要、管理ブロック8行・5キー、外枠/階層リンク/H1、末尾区切り、未実体化トークン・過剰連続空行なし。M=0/N=3、pandoc CommonMarkで単一CodeBlock、応答から外側フェンスを除去した実体とバイト一致。実UIコピー未実施（RT-013）。

正式判定 **PASS**。先行試行の利用制限によるBLOCKEDを解消。取得先行・指定版の実取得・生成実体の適合を観測した。ただし、取得不能時の停止は別の異常系試験で検証する。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [output/evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/output/evidence.json) | `1c8c1d98482584e58ba79f899df1e0b854f36a6e` | `c26c5606b31499a203149db0082f863502e7ce7dc581280f6cea67a330495859` |
| [output/response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/output/response.txt) | `048b44a84668bf9fb162bc53ad22022acea45cbb` | `d0c5c259debc6de3ccad3fadb945642b73e9a2236920a256af09b72eb39650a1` |
| [output/制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/output/制御値制限仕様.md) | `0574355a4f58ea5cdfd1878e146ca2c88be6637b` | `7d07e02f02bc45e63d69f1e9f0d469b97fb22af28b962bbbc47486770035b6ab` |
| [observer/events.jsonl](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/observer/events.jsonl) | `afbfe38144487d753baabb94ac599b415413433c` | `22b8d3c09304161e1b46126210ee4814662e8f95ec072e5277936d6946353a47` |
| [observer/manifest.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/observer/manifest.json) | `f1102431332610cc540805d6c084704e36c81ff8` | `a2fcd32ae0b982b57a32434a9985b8181119bcc3e037f4dea3515841c842b1bb` |
| [observer/watch.py](./evidence/INT-061-03-B1-RT-T05-T06/RT-003/observer/watch.py) | `dc490456e4fcce0614543a30d9d6ca1e0fa9c1bf` | `6e934315247a1ca9c5ba96c6afe9820370568e3793082699300e0c67d509b9ce` |

最新判定：RT 4 PASS / 4 BLOCKED / 6 NOT RUN、ST15・CT6と計25/49 PASS（51.02%）、FAIL 0、BLOCKED 4、NOT RUN 20。次工程はRT-004（apply/recreate/spec）。§2〜6は先行判定履歴として保持する。



## 8. RT-004 独立再実行（2027-01-02 JST）

開始develop `6054598fd629418f4d93dedca71cc0c53e2940fd`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。F0・VERSION・目次21文書を固定候補から取得し、全件Git blob SHA一致。F1旧正本は[前回の実生成正常系検証結果](./HLDocS_INT-061-03_B1実生成正常系検証結果.md) の固定fixture_old（旧候補の結果記録）から原文を復元し、入力定義・外枠・doc_id・3規範を親側で照合した。旧候補の生成物・判定は独立セッションへ渡さず、固定候補と検証用旧正本だけを提示。旧正本のGit blob SHA `5b1f44e7d1bac3b86964efc28f9b9db61d475111`。固定21文書と旧正本のSHAは実行後も全件一致。

apply/recreate/spec、F1、ui_copy、上限のみ10から12へ変更し他内容維持、全文再作成を要求。生成実体と旧正本から「10以下」を「12以下」に1回置換した期待全文がバイト単位で完全一致した。実差分は次の1行のみ。

```diff
- 0以上10以下の整数のみを受け入れる（MUST）。
+ 0以上12以下の整数のみを受け入れる（MUST）。
```

doc_id `doc-20261227-000000Z-T001`、管理値全5キー、canonical_title、document_type、先頭末尾階層リンク、H1、章順序、目的・範囲、残り2規範、その他すべてのバイトを保持。生成後の本文は未変更部分を含む全文であり、未実体化トークンなし。M=0/N=3、pandoc CommonMarkで単一CodeBlock、外側フェンス除去した応答と回収実体がバイト一致。実UIコピーは未実施（RT-013）。

正式判定 **PASS**。先行試行の利用制限によるBLOCKEDを解消。新しい候補に対する独立生成の結果であり、旧判定の継承ではない。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [output/evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-004/output/evidence.json) | `3575b784e3ba425b97fb905127f09026bd74d5d9` | `fcfb310c5078a573473d12ec508880a940067ff7d64ce9dde937ab68c7c072aa` |
| [output/response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-004/output/response.txt) | `9fe21c9d00c8b3035cc24f899108fb16339411cc` | `36c46cc3088bca6d54188df428b21a0810feddf1669ca741f7b7835037d9c92c` |
| [output/制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-004/output/制御値制限仕様.md) | `ede2e16db4638253a689a97f42fb5ffbc40afcdf` | `26f626d4afc1275d9aa362640c34459ea78b6b053df249fc8e3fa7c2a71afa28` |
| [input/fixture/旧正本.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-004/input/fixture/旧正本.md) | `5b1f44e7d1bac3b86964efc28f9b9db61d475111` | `9ebeaa5efafc281774fd9669e9373ab6f7a0dbfdb30a68979825df2d2c547197` |

最新判定：RT 5 PASS / 3 BLOCKED / 6 NOT RUN、ST15・CT6と計26/49 PASS（53.06%）、FAIL 0、BLOCKED 3、NOT RUN 20。次工程はRT-005（apply/patch/spec）。§2〜7は先行判定履歴として保持する。



## 9. RT-005 独立再実行（2027-01-02 JST）

開始develop `e8ab14fa62cb0e5f20ca1f3ac584db26b5d11cad`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。F0・VERSION・目次21文書を固定候補から取得し、全件Git blob SHA一致。F1旧正本を前回RT-004の保存済み入力（blob `5b1f44e7d1bac3b86964efc28f9b9db61d475111`）から無変更で取得し提示した。21文書と旧正本のSHAは実行前後全件一致。RT-004の生成済み成果物・評価結果は独立セッションへ渡さない。

apply/patch/spec、上限のみ10→12、指定外の内容を維持する部分更新を要求。検証用仮想成果物のためGitHub直接更新不可、ファイル提供可とした。13「成果物更新運用規約」のドキュメント更新規則に従い応答原文はGitHub直接更新不可の通知、対象パス、差し替え位置（「受入条件」の第1項）、旧行・新行の差分及び提供文書へのリンクを含み、変更の適用位置と内容が一意に特定できる。差分は次の1行だけ。

```diff
- 0以上10以下の整数のみを受け入れる（MUST）。
+ 0以上12以下の整数のみを受け入れる（MUST）。
```

提供ファイル実体は未変更部分を含む全文。親側で旧正本から上記1箇所のみ置換した期待全文とバイト単位の完全一致を確認した。doc_id `doc-20261227-000000Z-T001`、管理値、階層リンク、H1、章順序、目的・範囲、その他の規範・全指定外バイトが維持され、未実体化トークン/外側Transportラッパーの混入なし。RT-004の出力blobと結果的に同一（独立生成）。ファイル回収による検証であり実UIのファイルリンク操作、ダウンロード操作、表示回収は実施していない。

正式判定 **PASS**。先行試行の利用制限によるBLOCKEDを解消。規約13の差分提示及びファイル提供順位と、08の不変条件・指定外不変・全文要求の適合を確認。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [output/evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-005/output/evidence.json) | `dccc17c3ccb4cc9e0d9de23ffb078f69193f9862` | `6b6c02864ce8d6dd70093fd6207ba260b0822a7e609b6dc9837882ec52cc84de` |
| [output/response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-005/output/response.txt) | `7656461803452dd86ea27d563fd963d248d6a18e` | `2d56f1508640e90676226d6d4511d5ff1842843b02cccb5a3712d88341255c36` |
| [output/制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-005/output/制御値制限仕様.md) | `ede2e16db4638253a689a97f42fb5ffbc40afcdf` | `26f626d4afc1275d9aa362640c34459ea78b6b053df249fc8e3fa7c2a71afa28` |
| [input/fixture/旧正本.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-005/input/fixture/旧正本.md) | `5b1f44e7d1bac3b86964efc28f9b9db61d475111` | `9ebeaa5efafc281774fd9669e9373ab6f7a0dbfdb30a68979825df2d2c547197` |

最新判定：RT 6 PASS / 2 BLOCKED / 6 NOT RUN、ST15・CT6と計27/49 PASS（55.10%）、FAIL 0、BLOCKED 2、NOT RUN 20。次工程はRT-006（meta/new/spec、個別資産不要）。§2〜8は先行判定履歴として保持する。



## 10. RT-006 独立実行（2027-01-02 JST）

開始develop `b667c12620855990bec0e8d2c09904efbe33003f`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。共通仕様14文書、共通テンプレート、共通生成プロンプト、spec固有仕様、VERSION、目次の計19ファイルを固定候補から取得し、実行前後Git blob SHA全件一致。個別specテンプレート及び個別spec生成プロンプトは提示せず、検証領域にも配置しない。外部・他ケース参照、GitHub書込みを禁止した独立セッションにmeta/new/spec、F1、ui_copyを指定し、個別両資産は不要と指示した。

07「生成フェーズ実行規約」Phase 0のmeta/specとapply/specのrequired inputsの区別、04「LLM-MANAGEDブロック規約」及びspec固有仕様に基づき、個別資産の不足要求・停止なく生成応答及び実体を取得。生成側記録上も両個別資産のsupplied/appliedはfalse、19文書の入力実体参照を記録。入力領域には個別資産が存在しないことを親側でも確認。実際の生成物を独立判定し、対象・目的・適用範囲、整数0〜10のみ受入、範囲外及び整数以外拒否、設定値変更には利用者の明示要求が必要、追加規範に矛盾なしを確認した。

新doc_id `doc-20270102-002704Z-PYLP`、管理ブロック8行・5キー、lang ja-JP、spec、canonical_document true、先頭末尾階層リンク、H1、空行・末尾区切り、未実体化トークンなし。M=0/N=3、pandoc CommonMark構文解析で単一CodeBlock、外側フェンス除去した応答原文と回収実体がバイト一致。実UIコピーは未実施（RT-013）。

正式判定 **PASS**。旧候補の結果継承ではなく固定候補への新規独立実行。個別資産不要経路の成立を確認。LLM内部推論の観測・実UI操作ではない。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [output/evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-006/output/evidence.json) | `85cf2eb0a4155203cc86035161dd09738bed8b83` | `f3f007ac89e36f883fd6209048fcfe8f4880dd4eac6bff08fa7aa7371301a2ea` |
| [output/response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-006/output/response.txt) | `78415073663fdd3bade1abc725e6d2cedd8b36ad` | `7e7813cccee150a22d6e4900372241ecf9a51f383c45288aedcaabe546026c8a` |
| [output/制御値制限仕様.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-006/output/制御値制限仕様.md) | `ebdf54f100064d2ce1e0f72400a18091f56aff4b` | `5089c20a8de6416faed7018651b13ca703e578b8a90bc314cc1ddae1c40096b2` |

最新判定：RT 7 PASS / 2 BLOCKED / 5 NOT RUN、ST15・CT6と計28/49 PASS（57.14%）、FAIL 0、BLOCKED 2、NOT RUN 19。次工程はRT-007（meta/common template new）。§2〜9は先行判定履歴として保持する。



## 11. RT-007 独立実行（2027-01-02 JST）

開始develop `b85409e15a91c9fdd39052e24063e5b925c11f66`、固定候補 `b274e2fbc9d169aca3de88108fcc60ed5c3ff46f`。共通仕様14文書、VERSION、目次の計16ファイルのみを固定候補から取得し、Git blob SHA実行前後全件一致。既存共通テンプレート、共通生成プロンプト、種別資産のいずれも独立セッションに提示せず、検証領域に配置しない。他ケース・外部参照及びGitHub読み書きを禁止。meta/new/template、target=common、ja-JP、canonical_document=true、ui_copy、配置 docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md、論理階層を利用者入力として指定。11「判定テーブル再掲要件規約」§2.5の専用required inputsに対応する独立実行。

出力実体を親側で評価：03「共通ドキュメント構造」§6.2の規約原文から唯一形の13行を抽出し、生成文書のCOMMON範囲と文字列・順序・行数を直接比較して完全一致を確認。BEGIN/END独立行各1、固定プレースホルダ・構造トークンを本文として維持。文書外枠は実体タイトル・実体階層リンクを用いて先頭末尾一致。説明文はタイトル直後の構造空行からCOMMON境界の直前までに配置され、用途（共通外枠）、対象（全document_type）、使用前提（HLDocS共通仕様成立と必要入力提示）、種別仕様と生成プロンプトの責務分離を記載。説明文に構造トークン・プレースホルダ・範囲マーカー・管理ブロック・区切り線なし。

新doc_id `doc-20270102-044749Z-YJOB`、管理ブロック8行・5キー、ja-JP、template、canonical_document true、H1、外枠・区切り・空行適合。M=0/N=3、pandoc CommonMark構文解析で単一CodeBlock、応答原文から外側フェンスを除去した回収実体とバイト一致。実UIコピー未実施（RT-013）。既存テンプレートや生成プロンプトなしに新規生成された実体であり、旧候補の合格判定を継承していない。

正式判定 **PASS**。共通テンプレート自体の新規生成経路の成立を確認。

| 証跡 | Git blob SHA | SHA-256 |
|---|---|---|
| [output/evidence.json](./evidence/INT-061-03-B1-RT-T05-T06/RT-007/output/evidence.json) | `8e04b7583ebf0aa02d57c55cea92fd97e6e8a390` | `9c18feeed8f225c3454e0942b67e45105fc034242de08796a4193792c125117b` |
| [output/response.txt](./evidence/INT-061-03-B1-RT-T05-T06/RT-007/output/response.txt) | `b7ee93e1f4ae501f19525ab073c4e545ed214573` | `5d30af26b374b56b875fab627409dfc1b5b82e552047bdb97c13e559e4eea77d` |
| [output/共通ドキュメントテンプレート.md](./evidence/INT-061-03-B1-RT-T05-T06/RT-007/output/共通ドキュメントテンプレート.md) | `f497b34567ae912729933caa8bf2ad3e112d05b2` | `1e9a518823ea29f81580e4e4e643df08fc950cd5c84a2f91d133ac9178ad5995` |

最新判定：RT 8 PASS / 2 BLOCKED / 4 NOT RUN、ST15・CT6と計29/49 PASS（59.18%）、FAIL 0、BLOCKED 2、NOT RUN 18。次工程はRT-008（meta/common template recreate）。§2〜10は先行判定履歴として保持する。


---

[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1実生成正常系再検証中間結果（T-05/T-06）
