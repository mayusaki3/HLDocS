# INT-061-03：v0.6.1-preview 修正範囲・方針案

- 基点：main / VERSION 0.6.1-preview / 9a2d40c9e000ad3551da2800324bcd571216ddee
- 作成済み修正ブランチ：`hotfix/0.6.1-preview-document-generation`（起点との比較 identical、正本修正未着手）
- 根拠：[INT-061-01 指摘評価](./HLDocS_INT-061_指摘評価.md)
- 本書は方針確認用であり、仕様正本の変更や検証合格を表さない。

## 1. 追加確認：document_type横断のマーカー欠落

固定SHAの目次に記載された6種類の個別テンプレート・生成プロンプト全12ファイルを取得し、対象マーカーの文字列出現回数を計数した。

| document_type | BODY BEGIN/END | PROMPT BEGIN/END | Phase 0/7明記 |
| --- | --- | --- | --- |
| index | 0/0 | 0/0 | なし/なし |
| spec | 0/0 | 0/0 | なし/なし |
| testspec | 0/0 | 0/0 | なし/なし |
| note | 0/0 | 0/0 | なし/なし |
| minutes | 0/0 | 0/0 | なし/なし |
| usage | 0/0 | 0/0 | なし/なし |

- 全6種類にP-01、P-06と同様の不適合が確認された。個別プロンプトのPhase 0/7明記も全件なし。これは他種別でもP-04と同様の実行規則不足が疑われる根拠であり、各文書の全文の適合性監査とは区別する。
- applyで個別テンプレートと個別プロンプトを必須とする6種に影響する。specだけを修正すれば今回の事例の対応を優先できるが、残り5種の既知不適合は解消しない。
- 情報元：[目次](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md)、[LLM-MANAGEDブロック規約 §7–8](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md)。
- index：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/index/index%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/index/index%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)
- spec：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)
- testspec：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/testspec/testspec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/testspec/testspec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)
- note：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/note/note%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/note/note%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)
- minutes：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/minutes/minutes%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/minutes/minutes%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)
- usage：[テンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/usage/usage%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/usage/usage%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)

## 2. 修正方針の前提

- v0.6.1-previewのmeta/apply、supported_modes、required inputs、Phase 0〜7、既存の正本取得・識別子維持・FAIL-FAST・出力境界を維持する。v0.7.0の方式を先行導入しない。
- 既存の共通・個別プロンプトの自己完結実行規則は本修正でも維持する案とする。共通規則を個別プロンプトに再掲する際、各種別で矛盾のない同等の規則とする。プロンプトの再掲義務を緩和する規約変更は行わない。
- ただし、現行規約はPhase 3で章本文等を可変生成することを指示する一方、固定プレースホルダ一覧には章本文用の明示的なスロットがなく、未定義プレースホルダの導入を禁止する。本文テンプレートの命令文と実空行も範囲内に置けない。このため、資産のみの修正では十分でなく、共通ドキュメント構造／生成フェーズ実行規約の必要最小限の明確化・整合が必要。
- Phase 4で生成用範囲マーカー、可変スロット、構造トークンをどのように実体に変換するか、通常文書とテンプレート自体の生成・再作成の場合を区別する。既存の固定構造、合成時無加工およびPhase 6検証を維持する。採用する具体的トークン表記や種別固有の本文構成は設計工程で確定する。
- 共通プロンプトにはPhase 0の一般前提条件、取得可能情報優先規則、meta個別required inputsの優先、全supported_modes・required inputs、Phase 0〜7の実行可能な規則を整合させる。Traceabilityでtestspecからsec_idを確定する例外を禁止してしまう共通プロンプトの記述、およびspecプロンプトの利用者指示だけで新規sec_idを付与できるとの記述を正本に整合させる。UI出力で構造保持が必要な場合のtrue_out固定指定も既存Transport規約に整合させる。正本のTraceability/Transport規約そのものの変更は現時点では要求しない。
- 必須仕様未成立の既存資産の編集は、利用者承認の保守修正として区別し、既存の通常生成で成立したとは扱わない。修正後の正規運用で適合性を検証する。

根拠：[共通ドキュメント構造 §6.2–6.4](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md)、[生成フェーズ実行規約 §1–6](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md)、[判定テーブル再掲要件規約 §2](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/11_%E5%88%A4%E5%AE%9A%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md)、[前提条件 §4.5–4.6](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md)、[Traceability規約 §4](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/06_Traceability%E8%A6%8F%E7%B4%84.md)、[Transport Encoding規約 §5](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/05_Transport_Encoding%E8%A6%8F%E7%B4%84.md)。

## 3. 修正範囲案（利用者判断待ち）

| 案 | 対象 | 残る問題 |
| --- | --- | --- |
| A | 共通生成関連の必要最小限の規約・プロンプト、spec固有仕様・テンプレート・プロンプトだけを修正し、specの正規生成経路を復旧する。 | 他5種の既知マーカー欠落を残す。mainへマージ後も6種すべての正式生成が可能とは扱わない。 |
| B（推奨） | Aを第1段階としてspecの正規生成経路を先行復旧・検証し、同一修正ブランチ内で残り5種の同種不適合を是正する。6種を確認してからmainへマージする。 | Aより工数増。今回確認した生成関連の共通問題に限定し、旧版の全機能再設計・全規約監査は別作業。 |

共通仕様の変更候補：共通ドキュメント構造、生成フェーズ実行規約。生成関連資産：正式な共通生成プロンプト、対象種別の仕様・本文テンプレート・生成プロンプト。共通テンプレートの範囲は現状で所定の13行と一致しているため、当該範囲は変更しない。代替プロンプトの削除、VERSION変更、その他ファイルへの影響は別途判断する。

## 4. 検証・マージ条件案

1. 対象範囲の設計差分を確定し、テストケースを番号付きで定義した後、資産を修正する。
2. 静的照合：対象ファイルの必須マーカー、範囲内構造、プレースホルダの定義、必須定義、判定表・ENUMの正本一致、Phase順序、禁止参照形式、識別子維持。
3. 正常系：apply/new/spec、apply/recreate・patch/spec、meta共通テンプレート・共通プロンプトの既存運用の代表ケース。Bの場合は残る5種の代表正常系とそれぞれの固有制約を追加。実際のLLMセッションで正式生成した成果物を検査する。
4. 異常系：必要仕様・必須入力・マーカー欠落、重複、未定義プレースホルダ、構造違反、元正本未取得、無効mode、未確定・参照不能ID等を検出し、既存FAIL-FAST／生成失敗・保存禁止を維持する。
5. 差分を再取得し、main HEAD起点との整合、無関係な正本の変更がないこと、検証結果の対象SHA一致を確認する。未実施・BLOCKEDをPASSとせず、承認された範囲の必須ケースに合格した後にマージする。

本工程ではブランチ作成と調査だけ完了。修正、テストケース確定、動作検証、マージは未実施。
