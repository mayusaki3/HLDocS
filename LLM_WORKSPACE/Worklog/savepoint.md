# SavePoint — HLDocS v0.7.0-preview

## 作業状態

- 作業領域: メイン（develop）
- 現工程: SavePoint改善・スレッド機能・LLM最適化の仕様設計工程④（Core仕様群の修正差分案）
- 工程④の参照正本固定SHA: 413c66d237b305054ff952e60513820babcf6838
- 工程③の参照正本固定SHA: 54fdbcc63c907fa5ac57aabcc0a02485643e2434
- 工程②の参照正本固定SHA: 2446fdba188abfd69ec65405343b19b1034282de
- 2026-12-23: 照合開始時および終了時のdevelop HEADは固定SHAと一致。
- 従来の16文書の整合性修正工程は保留（前チャット報告5/16差分作成、0/16反映、CC対応表全体未復元）。今回の改善と混同しない。
- v0.6.1（main）は変更対象外。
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

## 次工程

Core仕様群の差分案を確認後、LLM_WORKSPACE仕様の修正差分を作成する。SavePointの保存契機と格納内容、領域、スレッド開始・再開・マージ・終了、最適化保存・同一結果更新省略・整理、Handoverを具体化する。その後、残るCapability・State Machine・Interaction・Workflowの整合差分およびCoreセルフ検証仕様を作成する。各差分の正本反映は承認後。既存16文書修正作業は保留を維持する。
