# SavePoint — HLDocS v0.7.0-preview

## 作業状態

- 作業領域: メイン（develop）
- 現工程: 割込み作業 INT-061（v0.6.1-previewの正式文書生成不成立の調査）
- 中断中: v0.7.0 SavePoint改善・スレッド機能・LLM最適化の仕様設計工程⑤完了、次工程はCapability関連差分作成。
- 中断時HEAD: a828068e730a67e62c8cffe6be86c1ffcbaf3975
- 工程⑤の参照正本固定SHA: c684e61152196b9a3ec689c3bc7193c77eefadda
- 工程④の参照正本固定SHA: 413c66d237b305054ff952e60513820babcf6838
- 工程③の参照正本固定SHA: 54fdbcc63c907fa5ac57aabcc0a02485643e2434
- 工程②の参照正本固定SHA: 2446fdba188abfd69ec65405343b19b1034282de
- 2026-12-23: 照合開始時および終了時のdevelop HEADは固定SHAと一致。
- 従来の16文書の整合性修正工程は保留（前チャット報告5/16差分作成、0/16反映、CC対応表全体未復元）。今回の改善と混同しない。
- 従来の改善作業ではv0.6.1（main）変更対象外。利用者の2026-12-26付の割込み指示に限り、別作業としてv0.6.1の修正・マージを対象とする。
- 今回の仕様本文変更: なし。静的・動的自己検証のPASS判定も未実施。
- 従来の保存ファイル: [HLDocS_Worklog.md](./HLDocS_Worklog.md)（blob 310ede402a55cb98dc6cc8526a03de43c9c17f51、SavePoint・スレッド・LLM最適化の確定事項と工程①）。同ファイルを参照し、本SavePointの最新工程と次工程を優先する。
- 既存LLM_WORKSPACE仕様§3.3はsavepoint.mdを指定しているが、照合時のWorklogにはHLDocS_Worklog.mdのみ存在したため、本ファイルを新規作成して再開入口を明確にする。過去記録は削除・改変しない。

## 工程②：正本照合で判明した点

1. Core起動後の完全性検証、State Machineへの移譲、通常運転の順序はCore起動条件§5–7、Core仕様§10–12、HLDocSとは§5・8に明記される。能力確認StateとHLDocS能力確認Workflowは移譲後の通常運転であり、Workflowの開始条件は能力確認Stateへの進入とSYSTEM Plan等を要求する。既存Work復元時にInitial Stateへ戻すことはState Machine仕様§4で禁止される。
2. Capability Provider仕様§4は照合主体として能力確認Workflowを記載する。Capability Context仕様§5–6およびTool仕様§8、Core基本制限§9は現在の能力、Provider、Restriction、対象、承認の確認を求める。したがって起動中の作業領域選択・最適化のためのGit利用を、未確認の能力や通常Workflowの先行開始で実現してはならない。
3. Capability登録簿§5.2の現登録はファイル参照・ファイル書込のみ。参照は内容取得、書込は新規作成または更新に限定される。リポジトリ一覧・版/差分参照とファイル削除は現在の定義に含まれると断定できない。Git参照・Git書込はCapability仕様中の例示であり、登録実体ではない。
4. LLM_WORKSPACE仕様§1の旧共通仕様成立条件、§3.4の旧保存契機、§5のState Machine主体の保存は新しいCore責務と整合するよう修正が必要。
5. Core完全性検証と最適化候補の適合性検証は目的が別。前者の検証管理情報は保存不可（Core仕様§10）。最適化結果は補助情報であって規約正本の候補ではない。保存結果を現在のPASSとして継承しない。

## 工程②：設計案（利用者の継続指示を受けた。正本への反映なし）

- 初回・再開共通: 正本によるCore起動 → 起動時Core完全性検証 → 作業領域確定に必要なExecution Capabilityだけを共通の確認規則で確認 → Git対象の場合はThreadsの存在確認・利用者選択/開始宣言 → 選択領域のSavePointを取得して復元入力の整合性確認 → 任意のLLM最適化および適用前検証、選択領域にのみ結果保存、適用規約確定 → State Machineが進入先を判定 → 既存の変更適用・制御移譲 → Initial State（新規）または復元対象State（既存Work）へ進入して通常処理。Core基本制限は全期間継続。
- 全能力の検証・通知は初回の既存能力確認State/SYSTEM Planに残す。Coreは起動時に必要な能力のみを共通判定規則で確認し、Capability Contextに反映する。既存Workの復元時には必要能力を再確認するだけで能力確認Stateへ戻さない。独立State/Workflowを追加しない。
- CoreはInteractionを介して領域選択を扱う。選択確定までメイン・スレッドのどちらにも書込まない。Git非利用の場合は従来運転が可能。Git対象で一覧取得に失敗した場合は「スレッドなし」とみなさない。対象を確定できない場合に復元・更新を開始しない。最適化の省略/失敗は選択済み領域で原規約に戻す。保存失敗や復元不能はそれぞれ既存の異常処理・利用者判断、不成立のCore完全性検証または制御移譲はCore復旧に従う。
- 選択領域の結果だけを最新1件保持する。起動・再開時に現在条件で最適化・適合性検証を行い、同一LLMモデル・環境・規約入力および生成結果が一致する場合は既存ファイルを再利用しGit書込を省略する。識別できない条件を同一と仮定しない。作業用のコミット更新自体を全規約の変更とみなさず、規約ファイルの内容同一性を根拠に扱う。既存PASSや古い最適化ファイルだけでは適用しない。
- スレッド終了に必要な削除と、一覧・正本パス/SHA・版照合に必要なGit参照能力の明示登録が必要。最小構成として「Git参照（必要なリポジトリ構造・版・差分参照）」と「ファイル削除」を追加候補とする。ファイル参照・書込は既存を利用する。実際の能力定義名・粒度・Provider条件は未確定。登録簿と個別仕様を整合して追加する。登録は実環境の利用可能性・実行許可を意味しない。
- 修正対象候補: Core仕様、HLDocSシステム起動条件、HLDocSとは、LLM_WORKSPACE仕様、Coreセルフ検証仕様、Capability Provider仕様§4、HLDocS能力確認Workflow§4–5、Capability登録簿と必要なExecution個別仕様、State Machine定義§5、Core復旧仕様（再移譲時の同じ準備・禁止境界）、Interaction仕様（起動中の選択・保存失敗通知に必要な範囲）。State Machine仕様§4・9、Core基本制限、Capability Context、Tool、Workflow、Capability外的要因セルフ検証仕様は既存規則を優先し、矛盾・不足が確認された部分だけ修正する。
- テスト候補: Gitなし、必要能力不明/失効、スレッドなしと取得失敗の区別、選択未確定での書込禁止、初回と既存Work復元の分岐、正本/最適化候補の差分と再検証、同一結果の保存省略、最適化失敗時の正本フォールバック、保存失敗時の利用者判断、復旧時の再移譲、削除・マージの作業領域境界。必須起動時静的検証と動的テストを混同しない。

## 参照先（固定SHA下）

- docs/ja-JP/仕様/00_Core/01_HLDocSとは.md
- docs/ja-JP/仕様/00_Core/02_HLDocSシステム起動条件.md
- docs/ja-JP/仕様/00_Core/03_Core仕様.md
- docs/ja-JP/仕様/00_Core/04_Core基本制限仕様.md
- docs/ja-JP/仕様/00_Core/05_Core復旧仕様.md
- docs/ja-JP/仕様/00_Core/07_CapabilityContext仕様.md
- docs/ja-JP/仕様/00_Core/08_Coreセルフ検証仕様.md
- docs/ja-JP/再構成ワーク/仕様/00_共通/05_LLM_WORKSPACE仕様.md
- docs/ja-JP/再構成ワーク/仕様/01_StateMachine/01_StateMachine仕様.md
- docs/ja-JP/再構成ワーク/仕様/01_StateMachine/02_StateMachine定義.md
- docs/ja-JP/再構成ワーク/仕様/02_State/能力確認State.md
- docs/ja-JP/再構成ワーク/仕様/04_Interaction/01_Interaction仕様.md
- docs/ja-JP/再構成ワーク/仕様/06_Workflow/HLDocS能力確認Workflow.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/01_Capability仕様.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/02_Capability登録簿.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/03_能力追加ルール.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/04_CapabilityProvider仕様.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/05_Capability外的要因セルフ検証仕様.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/Execution/ファイル参照.md
- docs/ja-JP/再構成ワーク/仕様/07_Capability/Execution/ファイル書込.md
- docs/ja-JP/再構成ワーク/仕様/09_Tool/01_Tool仕様.md

## 工程③：Execution Capability責務・粒度案（利用者継続指示により工程④の前提とする）

利用者の「進めて」により工程②から継続。develop HEAD 54fdbcc63c907fa5ac57aabcc0a02485643e2434 で開始時・終了時の一致を確認。Capability登録簿、ファイル参照・書込個別仕様、Capability仕様、能力追加ルール、Capability Provider仕様を再取得した。実環境でリポジトリ内ディレクトリの一覧とblob SHAの取得、コミット比較による固定SHAの一致確認を実行できた。削除Toolは仕様上確認できたが、対象を実際に削除する検証は未実施。

### 提案する追加能力

工程②ではGit参照とファイル削除の2追加候補を記載した。現行CapabilityのAVAILABLEは能力単位で判定されるため、一覧取得と版確認のいずれかだけを提供する環境を区別する必要がある。推奨は3つの独立したExecution Capabilityの追加。既存のファイル参照（repository_file_read）とファイル書込（repository_file_write、作成・更新）は変更しない。

| 名称（案） | 最小責務 | Provider意味条件（識別子案） |
| --- | --- | --- |
| ファイル一覧参照 | 指定範囲内のファイル・ディレクトリの存在と一覧を取得する。ファイル内容取得やGit版特定を必須としない。 | repository_directory_list |
| Git参照 | 指定リポジトリ・ブランチ・コミット・ファイルの版を識別できる情報を参照する。必要な対象のコミットSHA、blob SHA等を確認する。専用差分取得手段は必須とせず、取得した版の実体・版情報から変更を確認してよい。 | repository_revision_read |
| ファイル削除 | 指定対象リポジトリのファイルを削除する。複数ファイルやディレクトリ一括削除、Git履歴消去を能力成立の必須条件としない。 | repository_file_delete |

- 各CapabilityのProvider Referenceは個別仕様内に定義する。Provider名称や一つの製品のTool提供だけでAVAILABLEとしない。現在の環境で要求操作を確認し、個別の操作・対象・承認・制限を確認する。Capability Contextに新しい状態や階層を追加しない。
- 一覧取得失敗、不完全な取得、権限不足を「存在しない」と扱わない。スレッド選択・削除前の存在確認には必要範囲の完全な一覧を確認する（複数取得でもよい）。
- Git参照の版情報として名前のみを同一内容の根拠にしない。HEADコミットSHAとファイルのblob SHAを混同しない。差分確認は必要範囲で行い、専用の比較Toolを使用する場合も要求操作と実行条件を確認する。
- ファイル削除時には対象と現在の実体を確認し、必要な承認・Restrictionを満たし、実行結果を確認する。スレッド終了では許可された領域内のファイルだけを対象とし、未反映成果の破棄確認を省略しない。Gitの過去履歴は削除対象としない。
- 初回・再開時には実際に必要な参照能力のみ確認し、ファイル削除能力の欠如を理由に通常運転やスレッド参照を禁止しない。削除が必要な処理を開始する際に確認する。利用不能に備え自動的に他領域を操作しない。
- 追加対象案: Capability登録簿§5.2の追記、およびExecution/ファイル一覧参照.md、Execution/Git参照.md、Execution/ファイル削除.mdの3新規個別仕様。Provider仕様§4の主体共通化とCoreの確認順序は別の仕様修正差分に含める。
- 3能力への分離、名称とProvider意味条件は今回の提案であり、利用者の確定指示前。仕様本文の変更・能力追加E2E検証は未実施。

## 工程④：Core仕様群修正差分案（2026-12-25）

- 利用者の「進めて」により、工程③の3能力分離を前提に継続した。
- 固定SHA: 413c66d237b305054ff952e60513820babcf6838。開始時HEAD一致。差分案保存後の比較で、正本変更がなく追加ファイルのみであることを確認。
- 変更元を再取得し、4文書の章・位置を指定する具体的な修正差分案を作成・保存した。
- [HLDocS_Core修正差分案.md](./HLDocS_Core修正差分案.md)（blob 205041e33205dade722bfe16712a7bae6ed56615、保存commit 8a28127918c6522181196a73b598b3896093a2f2）。
- 対象: 01_HLDocSとは.md、02_HLDocSシステム起動条件.md、03_Core仕様.md、05_Core復旧仕様.md。
- Core仕様には必要なExecution Capability確認（§4.1）、作業領域およびSavePoint（§5.1/5.2）、領域制限（§8）、最適化結果の正本性分離（§9）、移譲準備（§11）、LLM最適化（新§14）等を規定する案を記載。
- 起動時Core完全性検証自体にGit参照が必要となる場合があるため、個別能力確認を検証後の一律処理にせず、当該操作に先立って行えるようにする。起動判定・正本取得の既存規則を変更せず、能力確認Stateの先行開始も要求しない。
- 復旧時の作業領域制限、保存結果不明を成功とみなさない扱い、正本変更とLLM_WORKSPACE更新の区別は確定方針から導出した設計案。正本には未反映。Coreセルフ検証のPASS判定や実環境での動作確認は未実施。
- Core基本制限仕様・Capability Context仕様は既存規則を維持。Coreセルフ検証仕様、LLM_WORKSPACE仕様、State Machine定義、Interaction、Workflow、Capability関連の具体的差分は未作成。
- 従来の16文書修正とv0.6.1は変更対象外。

## 工程⑤：LLM_WORKSPACE仕様修正差分案

- 利用者の継続指示を受け、工程④のCore差分案を前提として作成した。
- 固定SHA: c684e61152196b9a3ec689c3bc7193c77eefadda。開始時HEAD一致。差分案保存後の比較で正本未変更を確認。
- 変更元: docs/ja-JP/再構成ワーク/仕様/00_共通/05_LLM_WORKSPACE仕様.md（blob 5cbf91a6dd9bc8cc4a2893f0c1659b724ac80545）。既存仕様と確定事項、Core差分案を再取得。
- [HLDocS_LLM_WORKSPACE修正差分案.md](./HLDocS_LLM_WORKSPACE修正差分案.md)（blob 7c7be25daf398e9dbc3dd2b780ab43edd1592f8e、保存commit 68bbf38cd1d864715365817ec611c3b702375834）。第1～6章の差し替え案。旧共通仕様成立条件への依存を除き、保存責務をCoreに統一。
- SavePointは状態変化時の保存、応答完了前・復元困難な操作前の保存、再構成できない実内容と版情報の保存、保存失敗時の通知・判断、復元時の正本照合を規定。
- スレッドは既決の固定パス、開始・再開時の選択、領域内のみの更新、正本差分の影響確認、承認成果のメイン側マージ、メインだけのマージ記録更新と明示終了の方式を維持。
- 最適化は各領域で現在適用する一組のみ保持し、現在条件での最適化と検証後に同一結果のみ更新省略。新たな格納名result.mdと必要時の分割ファイルの参照管理を案として記載。
- 今回の実装詳細案: スレッド内Handover/Requestは必要時だけ作成、Handover完了後の記録整理を利用者確認に基づきCoreが実施、追加ファイル保存後の参照元更新、マージ済み成果の版識別と部分失敗時の再照合、スレッド別ファイル削除時はSavePointを最後にする、現存するマージ記録とのID衝突防止。専用一覧・ロック・終了要求・最適化世代管理は追加しない。
- 一覧取得不能でも明示的なメイン指定により安全に領域が確定できる場合はメインで開始可能とし、不明なスレッドの新規登録・削除・記録整理を行わない。
- 今回の詳細案は承認・全体検証前。正本本文は未変更。実環境での動作検証も未実施。v0.6.1および従来16文書修正は対象外。

## 中断作業の再開時の次工程

LLM_WORKSPACE差分案の確認後、関連仕様の整合差分を作成する。まずCapability Provider仕様、HLDocS能力確認Workflow、Capability登録簿および新規3Execution Capability個別仕様（ファイル一覧参照、Git参照、ファイル削除）を対象とする。その後、State Machine・Interaction・Workflowの必要範囲とCoreセルフ検証仕様を整合させる。各差分の正本反映は承認後。既存16文書修正作業は保留を維持する。

## 割込み作業 INT-061（2026-12-26）

利用者指示: 現状をSaveし、SansaClothの別チャットで指摘されたHLDocS 0.6.1-previewの正式文書生成不成立の対応を優先する。

- INT-061-01: 指摘内容の正本照合・評価。
- INT-061-02: 評価結果をv0.7.0へ反映。現時点の利用者見解はCore非影響、document_type別処理の段階で対応。実際の責務境界は0.7.0正本で確認する。
- INT-061-03: v0.6.1-previewから修正ブランチを作成し、修正・検証後にマージする。
- 指摘元: [SansaCloth 6822f5c](https://github.com/mayusaki3/SansaCloth/commit/6822f5cfde1bc81899c0ea8d911523c9710ea192)、[設計統合レビュー](https://github.com/mayusaki3/SansaCloth/blob/6822f5cfde1bc81899c0ea8d911523c9710ea192/LLM_Workspace/Worklog/reference-viewer-phase1-design-review.md)、[Worklog](https://github.com/mayusaki3/SansaCloth/blob/6822f5cfde1bc81899c0ea8d911523c9710ea192/LLM_Workspace/Worklog/reference-viewer.md)。
- 指摘対象: HLDocS main、報告時SHA 9a2d40c9e000ad3551da2800324bcd571216ddee、mode=apply、operation=new、document_type=spec。
- P-01: specテンプレートに境界マーカーが欠落。
- P-02: 共通生成プロンプトにapply/specのrequired inputs判定の再掲不足。
- P-03: 別共通プロンプトはmeta限定で流用できない。
- P-04: spec生成プロンプトのPhase 0～7実行規則不足。重複定義の要否も評価。
- P-05: spec固有仕様の必須定義不足（テンプレート範囲、成立条件、不成立時）。
- INT-061-01: 独立評価完了。P-01/02/04/05は不適合確定、P-03は代替プロンプト適用対象外の確認（独立した失敗原因ではない）。P-06: 共通・spec生成プロンプトのPROMPTマーカー欠落。P-07: specテンプレート内の命令文と可変スロット境界の問題。P-08: 共通生成プロンプト本文に禁止参照形式18箇所。main HEADは開始・終了時とも報告時SHAと一致。Phase 0で規約上停止する根拠を確認。実際の生成・全体監査は未実施。
- 評価記録: [HLDocS_INT-061_指摘評価.md](HLDocS_INT-061_指摘評価.md)（develop commit 431f089e492f5ca8d50182b825c9c06e6ef55547）。
- INT-061-02: develop固定SHA e9999d47d9dd4cfe05735f57e2a70e8c36645ae7で照合。Core変更不要。v0.7.0では常設テンプレート・プロンプト／meta/apply廃止を維持。document_typeの必要規則充足判定、実際の変更対処経路での必要段階・検査の非省略、固定構造・生成指示・可変本文の区別、未解決参照の混入防止、旧構造比較資料に依存する文書共通構造・Traceability規則の正本配置を後続工程で確認する。6種生成と異常系の回帰検証観点を追加。
- v0.7.0反映先: [v0.6.1機能再構成要件 §9](../../docs/ja-JP/再構成ワーク/v0.6.1機能再構成要件.md)（commit c5b1e15bf8631b3aa6fa9634e62e5839d29df90a）。再構成要件は開発中チェックリストで、spec正本の変更ではない。後続のdocument_type/文書生成処理再構成工程にて具体的な仕様差分・テストケースを確定し、動作検証する。
- INT-061-03: main HEADとVERSIONを再確認。修正ブランチ `hotfix/0.6.1-preview-document-generation` を固定SHA 9a2d40c9e000ad3551da2800324bcd571216ddee から作成し、比較 identical を確認。追加確認で、6種すべての個別テンプレートと生成プロンプト（計12ファイル）に必須範囲マーカーがないことを確認。規約の最小限の整合（本文生成スロット・Phase 4実体化等）と生成関連資産の修正が必要。A: spec優先の限定修正、B（推奨）: spec先行＋残る5種の同種不適合を同一ブランチで修正。詳細は [HLDocS_INT-061-03_修正方針案.md](HLDocS_INT-061-03_修正方針案.md)（commit bd451752dbb56e891a0b95d81f66ba7635a3aa4a）。
- 2026-12-27 利用者判断: B案を採用。spec先行復旧・検証後、残り5種を同一修正ブランチで是正し、6種検証後にmainへマージする。
- INT-061-03-B1: 固定SHA 9a2d40c9e000ad3551da2800324bcd571216ddeeから共通規約／spec固有仕様・生成資産を再取得。共通・spec修正設計案を [HLDocS_INT-061-03_共通・spec修正設計.md](HLDocS_INT-061-03_共通・spec修正設計.md)（commit 130cc23a416bc0127a2a2df8d8dab3c34c6303b9）に記録。5仕様候補（前提条件、生成プロンプト運用規約、共通ドキュメント構造、生成フェーズ実行規約、spec固有仕様）・3資産候補（共通生成プロンプト、spec本文テンプレート、spec生成プロンプト）。共通13行を維持、個別可変本文スロットBODY_CONTENTを追加する案、Phase 0〜7の入力条件・抽出・合成・実体化・前後検査を整合、meta例外維持。index説明文条件、closed setとtransport、Traceability整合も設計案に含む。具体的な差分は承認前、正規生成の実行結果ではない。
- 進捗: INT-061-01/02完了、INT-061-03 B案承認・共通/spec先行修正設計差分案を作成。次は差分案確認後、番号付きテストケースの定義、修正ブランチへの正本・資産反映、spec生成検証、その後5種への展開・検証・mainマージ。main/hotfixは起点から変更なし。develop仕様正本は未変更。従来v0.7.0差分案は保持。
- 2026-12-27 利用者「OK」：B1の共通・spec修正設計を承認。テスト定義工程へ移行。
- B1テストケース定義：[HLDocS_INT-061-03_共通・specテストケース.md](./HLDocS_INT-061-03_共通・specテストケース.md)（commit 5c4966ff9631e2a29b3ef857d7f6535f9c51bd56、blob 0d75ce2058611c23e8c317d346c66541b0b8be25）。静的15、契約フィクスチャ6、実生成正常14、異常14、計49件。8設計IDを網羅。全件未実施。NG-007はB2完了後の回帰用。結果注入・UI回収等で観測手段がない場合はBLOCKEDとし、静的検査で代替PASSとしない。
- T-01追加発見：05 Transport Encoding規約§5 ui_copy の外側フェンスN=M+1はM=1時に2文字となるためMarkdownフェンス不成立。最小修正案N=max(3,M+1)。B1-CT-006/RT-013で検証する。05変更は承認済みB1設計の範囲外なので追加承認待ち。実UI検証・正本修正未実施。
- 最新工程：B1テストケース定義完了。次工程はT-01の05追加修正要否確認、その後承認済み5仕様・3資産（追加承認の場合は05も）をhotfixに反映し固定候補SHAで検証。残り5種はB1検証後の別工程。main/hotfixは起点から変更なし。develop正本変更なし。中断中のv0.7.0作業・従来16文書差分の保留を維持。
- 2026-12-27 利用者「A」：T-01の05規約最小修正を承認。追加設計ID B1-D06、共通・specの対象は6仕様＋3資産（9文書）、テスト49件（9設計ID）。B1-ST-012/015、CT-006、RT-013の条件を確定。
- 念のためv0.7.0 Core影響評価を実施。固定SHA `bbead4f4fd90eb9fdf36a7f87b6848eb0aa87dc5` でCore正本8/8文書、Interaction、文書生成SubFlow/接続/セルフ検証、変更・情報参照Workflow、document_type、旧共通構造、保留中のCore差分案を参照。結果はCore追加差分不要。通常の文書提示・回収の規則であり、Coreの一般的な制御・停止通知・復旧契約は維持。developにも旧05同一blobが残る。COMP-06と文書生成再構成時の提示・回収条件を[再構成要件§9.4](../../docs/ja-JP/再構成ワーク/v0.6.1機能再構成要件.md)へ追記。Core正本・保留中差分・旧develop規約は未変更。静的影響評価であってCore完全性検証/動的評価PASSではない。
- hotfixの05_Transport_Encoding規約.md §5のみ先行修正し、N=max(3,M+1)を反映。commit `8b066f30983138096903dfacb59577a84940e1e1`、修正後blob `c9d766321a60e4f2fad354b586cfc45f97b84021`。固定SHAから内容再取得し、基準との差分は当該1文書2行の差し替えのみと確認。M=0〜5の計算値3,3,3,4,5,6を確認、正式な49ケースは未実施。07 Phase 6と両promptの検査整合はB1本体の修正時に行う。候補版が全体成立したとの判断、mainマージは未実施。
- 最新工程：T-01承認・Core影響評価・05先行反映完了。次工程はB1残り5仕様（01/02/03/07、spec固有仕様）・3資産の同一整合単位での修正、全9文書の静的・動的検証。その後残り5種の修正・検証、mainマージ。中断中のv0.7.0工程と従来16文書修正の保留を維持。
- 2026-12-27 利用者「OK」：B1残り8文書の修正反映を実施。hotfix `0367f116d8dfbe8ccdf6341b2b7dddc7665545b9`（親 `8b066f30983138096903dfacb59577a84940e1e1`）、基準版 `9a2d40c9e000ad3551da2800324bcd571216ddee` との差分は承認済み6仕様＋3資産（計9文書）のみ。共通テンプレートblob `75a5bc02a44c327f3cb64df6fa3cbf6e7ba8c1e6`、VERSION、T-01の05、残り5種個別資産は不変。全8文書の内容再取得一致、既存doc_id・canonical_title・document_type維持、範囲・Phase再掲のコミット前構造確認済。詳細と変更位置は[共通・spec修正設計 §9](./HLDocS_INT-061-03_共通・spec修正設計.md)。正式49件の試験は未実施、mainマージなし。
- T-02追加照合事項（未確定）：共通テンプレート自身の範囲外タイトル・階層リンクにプレースホルダが残り、03 §6.2.4、07 §6.2.1.1、08 §3、09 §4のmeta再作成・完成形規則と整合しない可能性。apply/specは範囲内13行のみ使用するため別問題。共通テンプレートファイルまるごとの不変方針維持のため未修正。13行維持・外枠のみ修復する案は追加承認要。B1-ST-003/ST-010、RT-007/008で検証し、正規生成失敗としては未確認。
- 最新工程：B1承認対象9文書修正反映完了（9/9）、候補版の正式検証0/49。T-02取扱い確認後、B1の固定版検証を実施。残り5種の設計・テスト・改訂・実証、全6種の検証後のmainマージは後続。v0.7.0 Coreおよび中断作業の正本は未変更。
