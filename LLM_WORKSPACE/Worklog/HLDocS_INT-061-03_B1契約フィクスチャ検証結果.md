[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1契約フィクスチャ検証結果

# INT-061-03-B1：契約フィクスチャ検証結果

- 日付：2026-12-29（JST）
- 利用者「ok」により、承認済み CT-001～006 を実施。
- 対象：HLDocS 0.6.1-preview / hotfix/0.6.1-preview-document-generation
- 基準 main SHA：`9a2d40c9e000ad3551da2800324bcd571216ddee`
- 固定候補 SHA：`fd35e6e8601f0ff975a268aa00e088e76272f662`（T-03/T-04反映済）
- 開始時 develop SHA：`292e50c2c4be08c0c8f444d83576ebd5a722deef`
- テスト定義 blob：`c477aae9047b8bcb2f1f4ca0561f5ea2a599a02f`
- [設計](./HLDocS_INT-061-03_共通・spec修正設計.md)、[テスト定義](./HLDocS_INT-061-03_共通・specテストケース.md)、[静的再検証結果](./HLDocS_INT-061-03_B1静的適合性再検証結果.md)
- 候補のVERSION、共通仕様14、4生成資産、spec仕様、目次の21文書を固定SHAから再取得し、返却blob SHAと候補treeを照合。実行に直接投入した3資産はUTF-8バイト列からGit blob SHAも再計算した。
- 実行環境：隔離されたLinux作業環境、Python 3.12.16、pandoc 3.1.11.1（commonmark入力、JSON AST出力）。LLM実生成ではなく、指定された契約例を明示的に作成して機械検査。LLMモデルによる実行は対象外。成果物は検証用フィクスチャであり、正式生成文書や他プロジェクト正本ではない。未承認の仕様変更は行わない。

## 1. 判定

| テスト番号 | 結果 | 照合結果 |
|---|---|---|
| B1-CT-001 | PASS | COMMON 13行、BODY 3行、合成15行。8行目のみBODY 3行へ置換。残り12行、BODY境界・内容は無加工。 |
| B1-CT-002 | PASS | Phase 3構造325 bytes同一。5束縛キー、必要位置確定、未定義/欠落キーを拒否。階層参照は仮想配置から目次へ解決。 |
| B1-CT-003 | PASS | 記法3種は各1回保持、全文一致、使用境界行だけ除去。 |
| B1-CT-004 | PASS | 共通templateと共通promptの両変種で規定範囲・文書全文が入力とバイト一致。 |
| B1-CT-005 | PASS | 前契約・後実体の2×2判定が一致。両方合格の場合だけ受入。 |
| B1-CT-006 | PASS | M=0～5の6変種。長さ、フェンス単独行、内側保持、CommonMark単一CodeBlock解析、元バイト列回収に全合格。 |

**6 PASS / 0 FAIL / 0 BLOCKED。** CTの全変種合格。ST 15 PASSを合わせ、同一固定候補で21/49件合格。RT 14件・NG 14件はNOT RUN（NG-007はB2候補が前提）。前工程の旧候補ST 13 PASS / 2 FAILの記録は保持。

## 2. 試験詳細

- CT-001: 共通template 18～30行とspec template 16～18行を独立行マーカーで抽出。03 §6.2.4の唯一形、spec §4.3およびテスト定義F2から別に期待構造を固定して、合成と照合した。
- CT-002: F1の検証用IDを使用。仮想配置は docs/ja-JP/仕様/制御値制限仕様.md とし、目次への相対パスは ../目次.md、階層は「仕様 > 制御値制限仕様」。実フォルダへのファイル追加はしていない。構造と束縛値を別オブジェクトにし、欠落・余剰キーを補助対照として加えた（正式NGの実行ではない）。構造SHA-256：`e8c310faae2a77f508f1f09f5b3d7d216d76f04243663b641d313485ff8dd13f`。
- CT-003: F2で指定された記法文を本文値に追加し、展開前の構造だけを一巡して置換した。実体化後の挿入値を再走査していない。出力実体は§4。
- CT-004: 候補資産の説明文＋規範範囲（マーカー込み）をDOCUMENT_BODYに束縛。templateは固定13行、promptは1120行を含み、文書全体を候補資産の元バイト列と比較した。template 1238 bytes、prompt 59922 bytes。共通template自体の実際のmeta生成では入力テンプレート非適用であるため、この試験はF2における本文値の不消費を確認する契約例であり、metaルートの実生成試験ではない。
- CT-005: 後検査には前契約の値・判定を渡さず、F1の規定実体に対する独立の固定期待値比較を使用。前検査側の異常は区切り線直後の必須空行トークンを1行除去、後検査側の異常は末尾階層リンク1行を除去した。追加した正/正・不正/不正は補助対照であり正式NG試験ではない。

| 前契約 | 最終実体 | 受入 |
|---|---|---|
| PASS | PASS | 可 |
| PASS | FAIL | 不可 |
| FAIL | PASS | 不可 |
| FAIL | FAIL | 不可 |

- CT-006: F1実体にF3の各記法を付加し、05 §5に基づいて外側開始・終了行を構成した。実際にCommonMarkパーサーで外側が単一CodeBlock（言語指定なし、内側全文一致）と解析されたことを確認した。ASTが末尾改行を除く性質と、外側行のみ取り除く元バイト列の回収を別々に検査した。LFを含むUTF-8バイト単位で比較。実ChatGPT UIの表示・クリップボード回収は未実施（RT-013）。

| 最大連続数 M | 外側長 N | 本文bytes | 構文 | 回収 |
|---:|---:|---:|---|---|
| 0 | 3 | 641 | PASS | PASS |
| 1 | 3 | 630 | PASS | PASS |
| 2 | 3 | 632 | PASS | PASS |
| 3 | 4 | 639 | PASS | PASS |
| 4 | 5 | 641 | PASS | PASS |
| 5 | 6 | 643 | PASS | PASS |

## 3. 参照した候補の文書・blob

[固定候補tree](https://github.com/mayusaki3/HLDocS/tree/fd35e6e8601f0ff975a268aa00e088e76272f662)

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
| [01_spec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/spec/01_spec_%E4%BB%95%E6%A7%98.md) | `6dd4a1ead1412b6bed72b58d0c59b781b742e2ce` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |

主な判定根拠：03 §2・4・6.2.4・6.3、07 §4・5・Phase 1～4・§6.0/6.1/6.2、04 §6、spec §4.3、05 §5。修正設計・テスト定義の期待値自体は変更しない。

## 4. 実行証跡

以下は実行から取得したJSON（文字列中の改行はJSONエスケープ）。マーカー範囲、束縛表、実体、変種別検査結果、SHA-256を含む。大きなCT-004本文は固定blob・行範囲・完全一致ハッシュで参照し重複保存しない。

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
        "toc_reference": true
      }
    },
    "B1-CT-003": {
      "status": "PASS",
      "checks": {
        "exact_output": true,
        "all_literal_tokens_once": true,
        "used_boundary_lines_removed": true,
        "literal_sentence_preserved": true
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
        "matrix_matches": true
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
        "blob": "0e3421b863843ccdd90321c18f5a7e9d4c5db6bd",
        "body_lines": [
          14,
          1135
        ],
        "range_lines": [
          16,
          1135
        ],
        "range_length": 1120,
        "value_bytes": 59544,
        "value_sha256": "30e5fdd51888db61d0903acd2a2471e90af34a28156d91650e66839490ae16e4",
        "input_sha256": "d39b18a8631996e751ad54ab7ebd0f59ee1b6aea2e5699a53e4f286b7beac724",
        "output_sha256": "d39b18a8631996e751ad54ab7ebd0f59ee1b6aea2e5699a53e4f286b7beac724",
        "input_bytes": 59922,
        "output_bytes": 59922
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
  }
}
~~~~~~

## 5. 検証再現用コード（実際に実行したフィクスチャランナー）

固定候補SHAから§3の共通ドキュメントテンプレート、specテンプレート、共通ドキュメント生成プロンプトを取得し、リポジトリ内パスをキー、値を content（UTF-8原文）および sha（Git blob SHA）とするJSONを標準入力に渡し、次のPythonを実行する。Pandoc commonmarkが必要。これは検証用の一時コードであり規約・本番プログラムの実装ではない。

~~~~~~python
import hashlib
import json
import posixpath
import re
import subprocess
import sys
from copy import deepcopy

# Input: fixed-SHA GitHub text and blob SHA for the three fixture assets.
# This is a fixture runner, not an implementation of HLDocS or an LLM harness.
assets = json.load(sys.stdin)
def sha256(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()
def gitblob(s):
    b = s.encode("utf-8")
    return hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
def asset(name):
    (p, a), = [(p, a) for p, a in assets.items() if p.endswith("/" + name)]
    assert gitblob(a["content"]) == a["sha"], p
    assert "\r" not in a["content"] and a["content"].endswith("\n"), p
    return p, a
def extract(s, begin, end):
    """Extract the one inclusive, ordered marker range, with exact lines."""
    lines = s.split("\n")
    assert lines.count(begin) == lines.count(end) == 1
    a, b = lines.index(begin), lines.index(end)
    assert a < b
    return lines[a:b+1], [a+1, b+1]

cp, ca = asset("共通ドキュメントテンプレート.md")
bp, ba = asset("specテンプレート.md")
pp, pa = asset("共通ドキュメント生成プロンプト.md")
common, cr = extract(ca["content"], "__COMMON_TEMPLATE_BEGIN__", "__COMMON_TEMPLATE_END__")
body, br = extract(ba["content"], "__BODY_TEMPLATE_BEGIN__", "__BODY_TEMPLATE_END__")
# Independent literal oracles transcribed from 03 §6.2.4 and F2 / spec §4.3.
ec = ["__COMMON_TEMPLATE_BEGIN__", "<LLM_MANAGED_BLOCK>", "<BLANK_LINE>",
      "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__", "<BLANK_LINE>",
      "# __TITLE__", "<BLANK_LINE>", "__DOCUMENT_BODY__", "<BLANK_LINE>",
      "<SECTION_SEPARATOR>", "<BLANK_LINE>",
      "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__", "__COMMON_TEMPLATE_END__"]
eb = ["__BODY_TEMPLATE_BEGIN__", "__BODY_CONTENT__", "__BODY_TEMPLATE_END__"]
em = ec[:7] + eb + ec[8:]
# CT-001: insert exactly one range without expanding any token.
merged = [y for x in common for y in (body if x == "__DOCUMENT_BODY__" else [x])]
ct1 = {"COMMON_13": common == ec, "BODY_3": body == eb,
       "merged_15": merged == em, "other_12_unchanged": merged[:7]+merged[10:] == common[:7]+common[8:],
       "BODY_unchanged": merged[7:10] == body}
results = {"B1-CT-001": ct1}
evidence = {"ranges": {cp: cr, bp: br}, "COMMON": common, "BODY": body, "merged": merged}

# F1/F2: fictitious file at docs/ja-JP/仕様/制御値制限仕様.md; no repo file is created.
meta = "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->"
normal = "## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。"
literal = "設定記法として " + chr(96) + "__BODY_CONTENT__" + chr(96) + "、" + chr(96) + "__DOCUMENT_BODY__" + chr(96) + "、" + chr(96) + "__BODY_TEMPLATE_BEGIN__" + chr(96) + " を文字列として使用する。"
values = {"LLM_MANAGED_BLOCK": meta, "TOC_REL_PATH": "../目次.md",
          "HIERARCHY_PATH": "仕様 > 制御値制限仕様", "TITLE": "制御値制限仕様",
          "BODY_CONTENT": normal}
keys = {"LLM_MANAGED_BLOCK", "TOC_REL_PATH", "HIERARCHY_PATH", "TITLE", "BODY_CONTENT"}
def contract(skeleton, bindings):
    """CT-002/005 fixture pre-check, independent of final output."""
    return (skeleton == em and set(bindings) == keys and
            all(isinstance(v, str) and v and not v.startswith("\n") and not v.endswith("\n")
                for v in bindings.values()) and
            bindings["LLM_MANAGED_BLOCK"] == meta and
            bindings["TOC_REL_PATH"] == "../目次.md" and
            bindings["HIERARCHY_PATH"] == "仕様 > 制御値制限仕様" and
            bindings["TITLE"] == "制御値制限仕様" and
            bindings["BODY_CONTENT"] == normal)

def expand(skeleton, bindings):
    """Expand one pass over source tokens; appended text is never scanned."""
    markers = {"__COMMON_TEMPLATE_BEGIN__", "__COMMON_TEMPLATE_END__",
               "__BODY_TEMPLATE_BEGIN__", "__BODY_TEMPLATE_END__"}
    out = []
    for line in skeleton:
        if line in markers:
            continue
        if line == "<LLM_MANAGED_BLOCK>":
            out.append(bindings["LLM_MANAGED_BLOCK"])
        elif line == "<BLANK_LINE>":
            out.append("")
        elif line == "<SECTION_SEPARATOR>":
            out.append("---")
        elif line == "[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__":
            out.append("[目次](" + bindings["TOC_REL_PATH"] + ") > " + bindings["HIERARCHY_PATH"])
        elif line == "# __TITLE__":
            out.append("# " + bindings["TITLE"])
        elif line == "__BODY_CONTENT__":
            out.append(bindings["BODY_CONTENT"])
        elif line == "__DOCUMENT_BODY__":
            out.append(bindings["DOCUMENT_BODY"])
        else:
            raise ValueError("Unexpected source token: " + line)
    return "\n".join(out) + "\n"

# Separate structure / values, with negative controls for missing and unknown keys.
before = "\n".join(merged).encode()
phase3 = deepcopy(merged)
bound = deepcopy(values)
missing = dict(bound); del missing["BODY_CONTENT"]
extra = dict(bound, UNKNOWN_SLOT="not a structural position")
ct2 = {"contract": contract(phase3, bound), "separate": phase3 is not merged and bound is not values,
       "identical_bytes": "\n".join(phase3).encode() == before,
       "all_required_keys": set(bound) == keys, "missing_rejected": not contract(phase3, missing),
       "unknown_rejected": not contract(phase3, extra),
       "toc_reference": posixpath.normpath(posixpath.join("docs/ja-JP/仕様", bound["TOC_REL_PATH"])) == "docs/ja-JP/目次.md"}
results["B1-CT-002"] = ct2
evidence["phase3"] = {"structure_sha256": sha256("\n".join(phase3)), "structure_bytes": len(before), "bindings": bound}
# A separately written fixture oracle for the final outer structure.
header = "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n"
footer = "\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n"
expected_normal = header + normal + footer
actual_normal = expand(phase3, bound)
evidence["normal_output"] = actual_normal
# CT-003: use the literal F2 example, compare the entire rendered text.
value3 = normal + "\n\n" + literal
actual3 = expand(phase3, dict(bound, BODY_CONTENT=value3))
tokens = ["__BODY_CONTENT__", "__DOCUMENT_BODY__", "__BODY_TEMPLATE_BEGIN__"]
ct3 = {"exact_output": actual3 == header + value3 + footer,
       "all_literal_tokens_once": all(actual3.count(x) == 1 for x in tokens),
       "used_boundary_lines_removed": not any(x in actual3.split("\n") for x in
           ["__COMMON_TEMPLATE_BEGIN__", "__COMMON_TEMPLATE_END__", "__BODY_TEMPLATE_BEGIN__", "__BODY_TEMPLATE_END__"]),
       "literal_sentence_preserved": literal in actual3}
results["B1-CT-003"] = ct3
evidence["literal_output"] = actual3
# CT-004: opaque body values drawn from actual fixed candidate assets.
# This tests the DOCUMENT_BODY contract, NOT the no-input-template meta route.
ct4 = {}
evidence["opaque_bodies"] = []
for name, path, a, begin, end in [
        ("template", cp, ca, "__COMMON_TEMPLATE_BEGIN__", "__COMMON_TEMPLATE_END__"),
        ("prompt", pp, pa, "__PROMPT_BEGIN__", "__PROMPT_END__")]:
    src = a["content"]; lines = src.split("\n")[:-1]
    r, rr = extract(src, begin, end)
    assert lines[8] == lines[10] == lines[12] == "" and lines[-4:-1] == ["", "---", ""]
    assert lines[9] == lines[-1] and lines[11].startswith("# ")
    toc, hierarchy = re.fullmatch(r"\[目次\]\(([^)]+)\) > (.+)", lines[9]).groups()
    v = {"LLM_MANAGED_BLOCK": "\n".join(lines[:8]), "TOC_REL_PATH": toc,
         "HIERARCHY_PATH": hierarchy, "TITLE": lines[11][2:],
         "DOCUMENT_BODY": "\n".join(lines[13:-4])}
    rendered = expand(common, v)
    rendered_r, rendered_rr = extract(rendered, begin, end)
    ct4[name+"_full_byte_match"] = rendered.encode() == src.encode()
    ct4[name+"_range_byte_match"] = rendered_r == r and rendered_rr == rr
    evidence["opaque_bodies"].append({"name": name, "path": path, "blob": a["sha"],
        "body_lines": [14, len(lines)-4], "range_lines": rr, "range_length": len(r),
        "value_bytes": len(v["DOCUMENT_BODY"].encode()), "value_sha256": sha256(v["DOCUMENT_BODY"]),
        "input_sha256": sha256(src), "output_sha256": sha256(rendered),
        "input_bytes": len(src.encode()), "output_bytes": len(rendered.encode())})
ct4["fixed_template_13"] = extract(ca["content"], "__COMMON_TEMPLATE_BEGIN__", "__COMMON_TEMPLATE_END__")[0] == ec
results["B1-CT-004"] = ct4

# CT-005: independent post-check uses only recovered fixture and the independent oracle.
def final_check(doc):
    return doc.encode() == expected_normal.encode()
bad_skeleton = phase3[:-3] + phase3[-2:]  # remove mandatory blank immediately after separator.
bad_doc = actual_normal[:actual_normal.rfind("[目次](")]  # remove entire footer line only.
matrix = []
for label, sk, final, pre_expected, post_expected in [
        ("valid/valid", phase3, actual_normal, True, True),
        ("valid/missing_footer", phase3, bad_doc, True, False),
        ("invalid/valid", bad_skeleton, expected_normal, False, True),
        ("invalid/missing_footer", bad_skeleton, bad_doc, False, False)]:
    pre, post = contract(sk, bound), final_check(final)
    matrix.append({"case": label, "pre": pre, "post": post, "accepted": pre and post,
                   "matches_expected": (pre, post, pre and post) ==
                   (pre_expected, post_expected, pre_expected and post_expected)})
results["B1-CT-005"] = {"normal_independent_oracle": actual_normal == expected_normal,
    "one_line_footer_removed": bad_doc.splitlines() == actual_normal.splitlines()[:-1],
    "one_structural_line_removed": phase3[-3] == "<BLANK_LINE>" and len(bad_skeleton) == len(phase3)-1,
    "matrix_matches": all(x["matches_expected"] for x in matrix)}
evidence["independence_matrix"] = matrix

# CT-006: CommonMark parser plus byte-exact extraction of the transport envelope.
# Pandoc's CodeBlock text omits the final line terminator; verify AST separately
# from byte-level roundtrip rather than equating normalized AST with recovered bytes.
tick = chr(96)
suffixes = ["値は整数である。", "記法 " + tick + "x" + tick + "。",
            "記法 " + tick*2 + "x" + tick*2 + "。"]
suffixes += [tick*m + "\nfixture 内部\n" + tick*m for m in (3,4,5)]
transport = []
for expected_m, (suffix, expected_n) in enumerate(zip(suffixes, (3,3,3,4,5,6))):
    doc = header + normal + "\n\n" + suffix + footer
    m = max((len(run) for run in re.findall(tick+"+", doc)), default=0)
    n = max(3,m+1)
    fence = tick*n
    wrapped = fence + "\n" + doc + fence + "\n"
    lines = wrapped.splitlines(keepends=True)
    recovered = "".join(lines[1:-1])
    ast = json.loads(subprocess.run(["pandoc", "-f", "commonmark", "-t", "json"],
                                    input=wrapped, text=True, capture_output=True, check=True).stdout)
    blocks = ast["blocks"]
    parser_matches = (len(blocks) == 1 and blocks[0]["t"] == "CodeBlock" and
                      blocks[0]["c"][0] == ["", [], []] and blocks[0]["c"][1] == doc[:-1])
    checks = {"max_run": m == expected_m, "fence_length": n == expected_n and n >= 3 and n > m,
              "exact_boundary_lines": lines[0] == lines[-1] == fence+"\n",
              "no_internal_closing": not any(re.fullmatch(" {0,3}"+tick+"{"+str(n)+",}[ \t]*\n?", l) for l in lines[1:-1]),
              "byte_roundtrip": recovered.encode() == doc.encode(),
              "commonmark_single_codeblock": parser_matches}
    transport.append({"M": m, "N": n, "suffix": suffix, "body_bytes": len(doc.encode()),
                      "body_sha256": sha256(doc), "recovered_sha256": sha256(recovered),
                      "checks": checks, "pass": all(checks.values())})
results["B1-CT-006"] = {"six_variants": len(transport) == 6, "all_variants": all(x["pass"] for x in transport)}
evidence["transport"] = transport
evidence["runtime"] = {"python": sys.version.split()[0], "pandoc": subprocess.check_output(["pandoc","--version"], text=True).splitlines()[0]}
out = {"results": {k: {"status": "PASS" if all(v.values()) else "FAIL", "checks": v}
           for k, v in results.items()}, "evidence": evidence}
print(json.dumps(out, ensure_ascii=False, indent=2))
~~~~~~

## 6. 次工程と制約

- 同一候補版のRT-001～014（独立検証セッションでの実LLM生成・回収可能成果物の検査）。
- NG-001～014（NG-007はB2前提）と残り5種の設計・修正・検証、全6種回帰、mainマージは未実施。
- 今回はWorklogへの報告・進捗・SavePoint保存のみ。hotfix正本、main、developのv0.7.0 Core・再構成仕様、保留中の16文書差分を変更しない。Core再監査や正式生成の成立宣言は行わない。

---
[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1契約フィクスチャ検証結果
