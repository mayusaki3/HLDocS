# INT-061-01：HLDocS 0.6.1-preview 正式文書生成不成立の指摘評価

- 評価日：2026-12-26
- 対象：mayusaki3/HLDocS / main / 0.6.1-preview
- 固定コミット：9a2d40c9e000ad3551da2800324bcd571216ddee
- main HEAD：調査開始時・終了時とも固定コミットと identical
- 事例：mode=apply / operation=new / document_type=spec（SansaCloth）
- 指摘元：[SansaCloth Worklog](https://github.com/mayusaki3/SansaCloth/blob/6822f5cfde1bc81899c0ea8d911523c9710ea192/LLM_Workspace/Worklog/reference-viewer.md)、[Phase 1設計統合レビュー](https://github.com/mayusaki3/SansaCloth/blob/6822f5cfde1bc81899c0ea8d911523c9710ea192/LLM_Workspace/Worklog/reference-viewer-phase1-design-review.md)
- 評価方法：報告内容と固定SHAの規約・正本の静的照合。SansaClothの文書生成を実際に再実行したものではない。また全document_typeの適合性監査ではない。

## 1. 指摘内容の再評価

| ID | 判定 | 評価・訂正 |
| --- | --- | --- |
| P-01 | 不適合確定 | specテンプレートのBODYマーカーが両方0回。共通テンプレートではCOMMONマーカーおよびDOCUMENT_BODYが各1回であり、その点は適合。 |
| P-02 | 不適合確定 | 共通生成プロンプトのrequired inputsは4つのmeta生成ケースのみ。apply/specの必須入力判定テーブルがない。個別spec生成プロンプトにも同テーブルなし。 |
| P-03 | 適用対象外の確認 | 目次が指す共通生成プロンプトが正式経路。別ファイルの_new.mdはmeta/prompt、_.mdはmeta/recreateに限定される。apply/new/specの代替にはならない。独立した生成失敗原因ではない。 |
| P-04 | 不適合確定 | 現行規約は共通・個別生成プロンプトにPhase 0～7の実行規則を内包することを要求する。個別spec生成プロンプトは本文規則のみでフェーズ実行規則を持たない。共通生成プロンプトもフェーズ列挙に対し実施規則が十分ではない。 |
| P-05 | 不適合確定 | spec固有仕様には生成対象specの本文構造・基本テンプレート形、テンプレート範囲解釈、固有成立条件・不成立時の扱いが明示されない。生成プロンプトとの関係は§5に記述があり、全面欠落とは扱わない。 |

根拠：
- P-01：[生成フェーズ実行規約 §4.1–4.2、Phase 1](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L150-L169)、[共通ドキュメントテンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[specテンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)。
- P-02：[LLM-MANAGEDブロック規約 §8.3](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/04_LLM-MANAGED%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF%E8%A6%8F%E7%B4%84.md#L213-L220)、[判定テーブル再掲要件規約 §2.3–2.5](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/11_%E5%88%A4%E5%AE%9A%E3%83%86%E3%83%BC%E3%83%96%E3%83%AB%E5%86%8D%E6%8E%B2%E8%A6%81%E4%BB%B6%E8%A6%8F%E7%B4%84.md#L97-L112)、[共通生成プロンプト §required inputs](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L56-L96)、[spec生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)。
- P-03：[目次](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md#L57-L58)、[別プロンプト_new.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88_new.md#L26-L35)、[別プロンプト_.md](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/_.md#L31-L37)。
- P-04：[生成フェーズ実行規約 §1](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L39-L66)、[生成プロンプト運用規約 §2.1](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L62-L88)、[共通生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)、[spec生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md)。
- P-05：[前提条件 §4.5](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/01_%E5%89%8D%E6%8F%90%E6%9D%A1%E4%BB%B6.md#L531-L581)、[spec固有仕様](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md)。

## 2. 追加確認事項

追加IDは今回の割込み評価内の管理番号であり、既存のCC番号には割り当てない。

| ID | 判定 | 内容 |
| --- | --- | --- |
| P-06 | 不適合確定 | 共通・spec生成プロンプト両方で __PROMPT_BEGIN__ / __PROMPT_END__ が各0回。共通ドキュメント構造§6.4.2の必須マーカーを満たさず、§6.4.3の必須要素を規定範囲として抽出できない。 |
| P-07 | テンプレートの責務不適合・設計要確認 | specテンプレートは章見出しに「記述する」「明示する」等の指示を含む。テンプレートは固定構造を担い、LLMへの命令文を含めてはならない。単にBODYマーカーを付加すると無加工合成されるため、生成対象の記述とはならない。可変スロットと固定構造の境界を仕様・テンプレート・プロンプトの間で明確にする必要がある。 |
| P-08 | 不適合確定 | 共通生成プロンプト本文にツール依存参照形式 contentReference / oaicite が18箇所。Traceability規約§6.1の禁止対象である。 |

根拠：
- P-06：[共通ドキュメント構造 §6.4.2–6.4.3](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md#L487-L519)。共通・個別生成プロンプトの全文でマーカー出現数を計数。
- P-07：[生成プロンプト運用規約 §6.1–6.3](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/02_%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88%E9%81%8B%E7%94%A8%E8%A6%8F%E7%B4%84.md#L352-L385)、[specテンプレート](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/10_document_type/spec/spec%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88.md)、[生成フェーズ実行規約 Phase 1–4](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/07_%E7%94%9F%E6%88%90%E3%83%95%E3%82%A7%E3%83%BC%E3%82%BA%E5%AE%9F%E8%A1%8C%E8%A6%8F%E7%B4%84.md#L719-L765)、[共通ドキュメント構造 §6.3](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/03_%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E6%A7%8B%E9%80%A0.md#L381-L411)。具体的な可変スロットの表現・規約改定方式は未決定。
- P-08：[Traceability規約 §6.1](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E4%BB%95%E6%A7%98/00_%E5%85%B1%E9%80%9A/06_Traceability%E8%A6%8F%E7%B4%84.md)、[共通生成プロンプト](https://github.com/mayusaki3/HLDocS/blob/9a2d40c9e000ad3551da2800324bcd571216ddee/docs/ja-JP/%E3%83%86%E3%83%B3%E3%83%97%E3%83%AC%E3%83%BC%E3%83%88/00_%E5%85%B1%E9%80%9A/%E5%85%B1%E9%80%9A%E3%83%89%E3%82%AD%E3%83%A5%E3%83%A1%E3%83%B3%E3%83%88%E7%94%9F%E6%88%90%E3%83%97%E3%83%AD%E3%83%B3%E3%83%97%E3%83%88.md#L121-L154)（本文全体で18出現）。

マーカーの機械的照合結果：

| 正本 | COMMON BEGIN/END | BODY BEGIN/END | PROMPT BEGIN/END | DOCUMENT_BODY |
| --- | --- | --- | --- | --- |
| 共通テンプレート | 1/1 | 0/0（対象外） | 0/0（対象外） | 1 |
| specテンプレート | 0/0（対象外） | 0/0 | 0/0（対象外） | 0 |
| 共通生成プロンプト | 対象外 | 対象外 | 0/0 | 対象外 |
| spec生成プロンプト | 対象外 | 対象外 | 0/0 | 対象外 |

## 3. 生成不能の根拠と問題の層

- Phase 0：P-05（document_type別仕様未成立）とP-02（必須判定表不足）はそれぞれ生成開始を阻止する規約上の根拠となる。
- Phase 1：仮にPhase 0が解消しても、P-01によりテンプレート抽出不可。実際にPhase 1に進行したとの意味ではない。
- Phase 2以降：P-07の固定構造と可変情報の境界不整合は、単純なマーカー追加で解消しない。
- プロンプト成立・適合性：P-04・P-06・P-08が残存。P-03は代替経路として適用できないという確認。
- したがって、当該apply/new/specを正規手順で生成不能とした別チャットの判断は妥当。利用者側の入力追加や規約無視では是正できず、HLDocS側の生成関連資産の整合が必要。

## 4. 修正方針の検討対象（未確定）

- v0.7.0：共通の文書生成処理・適用条件・document_type固有の意味論と構造の責務を分離し、共通フェーズ制御の重複再掲を必要とするかを再評価する。Core変更は現時点では想定しないが、実際の影響範囲はdevelop正本を取得し確認する（INT-061-02）。
- v0.6.1-preview：報告時のmainを基準に修正ブランチを用い、成立条件・生成関連資産を整合させ、apply/new/specの正常系および欠落時停止の異常系を検証する。現行共通規約の重複実行規則を維持するか、必要な共通規約修正を行うかは設計上の判断事項。無条件で変更しない（INT-061-03）。
- 本件でspec固有仕様自体が未成立のため、既存の通常生成・再作成機構をそのまま使った修正には循環的な問題がある。修正作業は承認された保守作業として区別し、通常生成を成功したように扱わない。正規運用の適合性は修正後に検証する。
- 他document_typeの同様の不足の有無、全規約・全形式の適合性、実際のLLMによる文書生成結果は未検証。修正ブランチの範囲およびマージ前の合否基準は後工程で決定する。

## 5. 結果

INT-061-01：評価完了。v0.6.1-preview/mainの仕様・テンプレート・プロンプトへの変更なし。次工程はINT-061-02。INT-061-03のブランチ作成、修正、検証、マージは未実施。
