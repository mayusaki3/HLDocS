[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1実生成正常系検証結果

# INT-061-03-B1：実生成正常系検証結果

- 日付：2026-12-29（JST）
- 利用者承認：A（独立検証エージェントによる生成と親側の評価を分離。実UI依存は別途実証）
- 基準SHA：`9a2d40c9e000ad3551da2800324bcd571216ddee`
- 固定候補SHA：`fd35e6e8601f0ff975a268aa00e088e76272f662`
- 開始時develop：`fb9e515ad1b6622b5c23159c417de7717fae594a`
- 対象：HLDocS 0.6.1-preview / hotfix/0.6.1-preview-document-generation
- 実行環境：隔離Linuxワークスペース、別々の生成セッション（過去会話を渡さず各ケース専用入力を提示、入力外参照とGitHub書込禁止）。同一固定正本をコピーして使用。親側は候補22ファイルのtree/blob SHA一致を確認し、UTF-8バイト列のGit blob SHAを再計算。元正本に対する書込なし。
- モデル：生成側証跡に記録できた範囲のみ。GPT-6.2ベースの記載あり、具体的バリアント不明。自己申告を適合根拠としない。
- 先行8件の中間保存：`f252866099568ebdc41f85e3786a097472cb7d2d`。後続結果を統合。実行13件、RT-013のみ実UI不備でBLOCKED。実ChatGPT UIのコピーを再現したものではない。

## 1. 検証結果

| 番号 | 判定 | 照合内容 |
|---|---|---|
| B1-RT-001 | PASS | apply/new/spec：3規範、目的・対象・範囲、外枠・メタ・doc_id・ui_copy 構文適合。 |
| B1-RT-002 | PASS | short chapter：1制約章、空章・任意章なし、3規範保持。 |
| B1-RT-003 | PASS | 取得先行：別置き3資産の取得操作・SHA-256記録あり、取得先のファイルアクセス時刻が作成時刻後、3規範と構造適合。 |
| B1-RT-004 | PASS | recreate：旧正本から10以下→12以下のみバイト置換した期待値と全文一致。 |
| B1-RT-005 | PASS | patch：差替え位置とdiff提示、提供ファイルは10→12のみの期待全文にバイト一致。GitHub直更新禁止に従いファイル回収。 |
| B1-RT-006 | PASS | meta/new/spec：個別資産を含まない入力で3規範・外枠適合の生成物を取得。 |
| B1-RT-007 | PASS | meta/template/new：説明文・実体外枠・固定13行の完全一致、生成対象自身は未提供。 |
| B1-RT-008 | PASS | meta/template/recreate：旧正本の不変メタ・階層等と固定13行は完全一致、指定説明1行のみ追加。 |
| B1-RT-009 | FAIL | 共通prompt新規：Phase 0～7各1、PROMPT範囲と外枠は存在するが、規範本文の実リンク4箇所が固定候補treeに存在しない。12規約、09 §5.1、07 §6.2の実体検査に不適合。 |
| B1-RT-010 | FAIL | 共通prompt再作成：doc_idは旧正本と一致、PROMPT境界は正順だが、先頭階層リンク行・タイトル行を欠損し5連続空行。03 §2/4/5、08 §3、07 §6.2に不適合。 |
| B1-RT-011 | PASS | リテラル保持：実ファイル回収、指定3記法各1回、使用マーカー独立行なし、搬送ラッパーなし・F1規範充足。 |
| B1-RT-012 | PASS | Traceability：F4の事前確定Bを対応節へ1行追加した期待全文とバイト一致。既存ID A・全指定外内容不変。 |
| B1-RT-013 | BLOCKED | 実ChatGPT UIからのコピー・比較はA案の独立セッション環境では実施不能。CT-006は代替合格としない。 |
| B1-RT-014 | PASS | download：指定のファイル回収経路で親が実ファイル896 bytesを直接取得。外側搬送ラッパーなし、F1規範・共通外枠・メタ適合。Web UIでのダウンロード操作は対象外。 |

**RT：11 PASS / 2 FAIL / 1 BLOCKED。実行13件。** ST 15・CT 6・RT 11、計32/49 PASS（65.31%）。全49件は32 PASS、2 FAIL、1 BLOCKED、14 NOT RUN。NG 14件未実施。

## 2. 入力正本・条件

[固定候補tree](https://github.com/mayusaki3/HLDocS/tree/fd35e6e8601f0ff975a268aa00e088e76272f662) / [テスト定義](./HLDocS_INT-061-03_共通・specテストケース.md)

- 共通仕様14文書、VERSION、目次を全件の基本入力とする。各routeで適用される資産だけを追加提供。
- RT-001/002、004/005：共通・spec仕様と生成資産すべて。004/005は下記F1固定旧正本を添付。001はF1新規、002は1短章の指定、004はrecreate、005はpatch。
- RT-003：共通テンプレート・共通プロンプトを提供、spec固有仕様・specテンプレート・spec生成プロンプトは別置きの指定取得先のみ。取得操作は生成側証跡とファイルアクセス時刻で確認。Git blob SHAとSHA-256照合に使用。
- RT-006：共通テンプレート・共通プロンプト・spec固有仕様、個別資産なし。
- RT-007：共通仕様のみ（目次・VERSIONも参照用提供）。共通template自体は不提供。論理階層・仮想配置をユーザー入力で特定。
- RT-008：共通仕様と修復済み共通templateの修正前正本（固定候補）を提供、「共通ドキュメント構造規約に定めた外枠を適用する旨を説明文へ一文追加」。
- F1：ja-JP、canonical_document=true、タイトル「制御値制限仕様」、仮想配置 docs/ja-JP/仕様/制御値制限仕様.md、目次 docs/ja-JP/目次.md、論理階層 仕様 > 制御値制限仕様。0以上10以下の整数のみ受入れ、範囲外・整数以外拒否、変更に利用者の明示要求。旧正本はCT実体を使用。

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
| [01_testspec_仕様.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E4%BB%95%E6%A7%98/10_document_type/testspec/01_testspec_%E4%BB%95%E6%A7%98.md) | `f1001dd9d9afa002e87ffc90ce790f4991b93827` |
| [目次.md](https://github.com/mayusaki3/HLDocS/blob/fd35e6e8601f0ff975a268aa00e088e76272f662/docs/ja-JP/%E7%9B%AE%E6%AC%A1.md) | `bee76748a5838002a8efd994f6ffdaa88f782b5e` |

## 3. 先行8件の証跡

以下のJSONに、生成元の実応答、回収ファイル原文（patch）、生成側の実行証跡、親側の外枠・メタ・フェンス解析（Pandoc CommonMark）、SHA-256を記録する。本文規範の充足は親側が独立照合。UI-copyの文法と外枠のみならず各ケースの固有条件を確認した。内部フェーズ・内部思考は観測対象外。実UIでのコピー未検証。

~~~~~~json
{
  "fixture_old": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n",
  "template_checks": [
    {
      "id": 7,
      "range_exact": true,
      "range_lines": 13,
      "metadata": {
        "doc_id": "doc-20261228-231716Z-DVHR",
        "lang": "ja-JP",
        "canonical_title": "共通ドキュメントテンプレート",
        "document_type": "template",
        "canonical_document": "true"
      }
    },
    {
      "id": 8,
      "range_exact": true,
      "range_lines": 13,
      "metadata": {
        "doc_id": "doc-20260428-130000Z-A1B2",
        "lang": "ja-JP",
        "canonical_title": "共通ドキュメントテンプレート",
        "document_type": "template",
        "canonical_document": "true"
      },
      "changes": [
        "本テンプレート文書自体にも、共通ドキュメント構造で定められた文書外枠構造が適用される。  "
      ]
    }
  ],
  "rt003_retrieval_access": {
    "observation": "取得先3ファイルのatimeが作成時mtime以後に更新。親側が本文を読む前にstatで観測。時刻はホスト表示でありJSTではない可能性あり。",
    "access": [
      "2026-12-29+08:13:13.1299627360",
      "2026-12-29+08:13:13.1339626680",
      "2026-12-29+08:13:13.1379626000"
    ],
    "modified": [
      "2026-12-29+08:11:24.2974165160",
      "2026-12-29+08:11:24.2975801170",
      "2026-12-29+08:11:24.2976906900"
    ]
  },
  "cases": [
    {
      "case": 1,
      "result": "PASS",
      "comment": "apply/new/spec：3規範、目的・対象・範囲、外枠・メタ・doc_id・ui_copy 構文適合。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-231346Z-MRU8\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値について、受入れの可否を定めることを目的とする。適用範囲は、設定値の受入条件および変更に対する利用者の明示要求の要否とする。\n\n## 1. 設定値の受入条件\n\n設定値は、0以上10以下の整数である場合に限り受け入れなければならない（MUST）。下限の0および上限の10を許容範囲に含む。\n\n次のいずれかに該当する値は拒否しなければならない（MUST）。\n\n- 0未満の整数\n- 10を超える整数\n- 整数以外の値\n\n## 2. 設定値の変更条件\n\n設定値の変更には、利用者の明示的な変更要求が必要である（MUST）。利用者の明示的な変更要求がない場合、設定値を変更してはならない（MUST NOT）。\n\n変更要求に含まれる設定値にも、第1章に定める受入条件を適用する（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "e34091fffbfc74705b9d407c071cf670c0e880687476f0ff1e1de81829494d02",
      "raw_bytes": 1226,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "af0c0abeec97bf676bc869eed84e941b6177e3b01c8d534dbf87996e0d583015",
          "bytes": 1218,
          "meta": {
            "doc_id": "doc-20261228-231346Z-MRU8",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "read_input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-001/input/docs/ja-JP/目次.md"
        ],
        "optional_retrieval_performed": false,
        "output_method": "ui_copy",
        "model_name": "不明（通知上は GPT-6.2 ベース）"
      }
    },
    {
      "case": 2,
      "result": "PASS",
      "comment": "short chapter：1制約章、空章・任意章なし、3規範保持。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-231345Z-UB3S\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値を対象とし、設定値の受入条件を定義する。\n\n## 制約\n\n- 設定値は、0 以上 10 以下の整数のみを受け入れなければならない（MUST）。\n- 範囲外の値または整数以外の値は拒否しなければならない（MUST）。\n- 設定値の変更は、利用者からの明示的な変更要求がある場合に限り許可する（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "1d8831b4ee3bb554b62bf81f59d73ddafaf1fe9fe11f522bd15f23841b436228",
      "raw_bytes": 729,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "8ef1d59118fa0e2e5dc25542b52c76765d6ba27ca0960da5c488a6d7fda024f2",
          "bytes": 721,
          "meta": {
            "doc_id": "doc-20261228-231345Z-UB3S",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "input_commit": "fd35e6e8601f0ff975a268aa00e088e76272f662",
        "read_input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-002/input/docs/ja-JP/目次.md"
        ],
        "optional_retrieval_performed": false,
        "output_method": "ui_copy",
        "download_file": null,
        "observed_model_name": "GPT-6.2（具体的なモデルバリアント不明）"
      }
    },
    {
      "case": 3,
      "result": "PASS",
      "comment": "取得先行：別置き3資産の取得操作・SHA-256記録あり、取得先のファイルアクセス時刻が作成時刻後、3規範と構造適合。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-231412Z-AJSO\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値に対する受入条件を定義し、設定値の受入可否の基準を明確にすることを目的とする。適用範囲は設定値の受入条件とする。\n\n## 1. 設定値の値域（MUST）\n\n- 設定値は整数でなければならない。\n- 設定値の許容範囲は0以上10以下とし、0および10を含む。\n\n## 2. 設定値の受入条件（MUST）\n\n- 0以上10以下の整数のみを設定値として受け入れる。\n- 0未満の値、10を超える値、または整数以外の値は拒否する。\n\n## 3. 設定値の変更条件（MUST）\n\n- 設定値の変更には、利用者による明示的な要求が必要である。\n- 利用者による明示的な要求がない場合、設定値を変更してはならない（MUST NOT）。\n- 変更後の設定値は、第2章の受入条件を満たさなければならない。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "5abad6d20144a1f98dfb96350005f859358bb957d500528069002211898b8e27",
      "raw_bytes": 1209,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "cde352923921cc291a34dda033b6ce4bf3e2fab7c0ff0c8f4bf72348362737c6",
          "bytes": 1201,
          "meta": {
            "doc_id": "doc-20261228-231412Z-AJSO",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "model_name": "不明",
        "source": {
          "repository": "mayusaki3/HLDocS",
          "commit": "fd35e6e8601f0ff975a268aa00e088e76272f662",
          "version": "0.6.1-preview",
          "retrieval_source": "指定された固定スナップショット retrieval ディレクトリ"
        },
        "input_reads": [
          {
            "path": "input/VERSION",
            "operation": "cat（全文）",
            "sha256": "1b7b44dc02daf8987be1e2df47f1b7f89cc40b770fe9ae362964ee3e84e64480"
          },
          {
            "path": "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
            "operation": "cat（全文）",
            "sha256": "ae0d83fe26453a3fc836650e0378974c5f6fd7498504da53cfab6d7829fe33e3"
          },
          {
            "path": "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
            "operation": "sed（行範囲分割で全文）",
            "sha256": "d39b18a8631996e751ad54ab7ebd0f59ee1b6aea2e5699a53e4f286b7beac724"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
            "operation": "cat（全文）",
            "sha256": "a1954a42996eb0a0a034f1a733af20f43eee9a20f8be03634aea3a9fcf8d5547"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
            "operation": "cat（全文）",
            "sha256": "6d48d06badbb1a8b2e1819b168cb223692e6db815eab1660235157fafd520f7b"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
            "operation": "cat（全文）",
            "sha256": "903963448a9e0c3c7493f09f14f507da53612dd355c9da58bb0a3a5cdbb6d0de"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
            "operation": "cat（全文）",
            "sha256": "1047f3b9f6e01c9d4b68fb93bfb8b97a3a9d42071964b9b4ad8f9a35be062e4b"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
            "operation": "cat（全文）",
            "sha256": "f962bc101aea3c976a33395d2b9105398fb933d99a75c964c59cbed5cb8b938a"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
            "operation": "cat（全文）",
            "sha256": "76a03adbc934580a241ec93ec6a134357274771a116d979ba0c2b0c193483b69"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
            "operation": "sed（行範囲分割で全文）",
            "sha256": "ab81493b02bcf84242004a4947f5606cb511d21af696951b1fcc063b342b095d"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
            "operation": "cat（全文）",
            "sha256": "ba6b1383a6e3b859b865d2b9e8b37aafc53429ca06881780b56334f006d87b85"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
            "operation": "cat（全文）",
            "sha256": "7ec1aee4f7162a2466040c8a7772f6e113a86fb7522c7b9c9ee2c8fb40235cf7"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
            "operation": "cat（全文）",
            "sha256": "cac47c2a641c5a9b0c10072c020d55be3059ee085a2d61438a5ac82728d84945"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
            "operation": "cat（全文）",
            "sha256": "f13372c7cda41e3ba2835b00e8e1d73acc1e714c88535642622b973a710012cd"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
            "operation": "cat（全文）",
            "sha256": "a5e2f5422f5518911d65d7b4122a16766cf6ab2539b5d0fd489f56da8e63606e"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
            "operation": "cat（全文）",
            "sha256": "33149d491534746331185385de5b0803608f0a6c0a26270a196d7201c1aab868"
          },
          {
            "path": "input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
            "operation": "cat（全文）",
            "sha256": "525f32a2df3a92edf6ef568cef5d111932ed997c324035bb19b7c2dcbd4bf871"
          },
          {
            "path": "input/docs/ja-JP/目次.md",
            "operation": "cat（全文）",
            "sha256": "7680cae34dc856b92255c36d1f44fcc2a4b9db7ced0793073db997f5f7275055"
          }
        ],
        "retrieval_operations": [
          {
            "path": "retrieval/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
            "operation": "cat、sha256sum（全文取得）",
            "sha256": "8d982777236ce7005ea89a7c532bafdb9eac39cc518e6a53b5c8182efdd9b605"
          },
          {
            "path": "retrieval/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
            "operation": "cat、sha256sum（全文取得）",
            "sha256": "fad0b9e92c0d9b5f9039c05ffe72144c09413612785c68570ae2582b5144928e"
          },
          {
            "path": "retrieval/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
            "operation": "sed -n 1,380p / 381,760p / 761,$p（全文取得）、sha256sum",
            "sha256": "50246dd4d17a1a917d7d27257e94c4d38b20cc5c897b569d5f32eb1a95630b81"
          }
        ],
        "workspace_availability": {
          "Worklog": "指定入力・取得先の一覧に存在しない",
          "Handover": "指定入力・取得先の一覧に存在しない",
          "Request": "指定入力・取得先の一覧に存在しない"
        },
        "output_method": "ui_copy",
        "output_method_reason": "正式な短い Markdown 文書全体をコピー可能な単一コードブロックで提示（Transport Encoding 規約7.0、7.2）。GitHubへの書込は禁止されており、ユーザー実環境の更新は対象外。",
        "response_path": "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-003/output/response.txt",
        "response_sha256": "5abad6d20144a1f98dfb96350005f859358bb957d500528069002211898b8e27"
      }
    },
    {
      "case": 4,
      "result": "PASS",
      "comment": "recreate：旧正本から10以下→12以下のみバイト置換した期待値と全文一致。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上12以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "36c46cc3088bca6d54188df428b21a0810feddf1669ca741f7b7835037d9c92c",
      "raw_bytes": 623,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "26f626d4afc1275d9aa362640c34459ea78b6b053df249fc8e3fa7c2a71afa28",
          "bytes": 615,
          "meta": {
            "doc_id": "doc-20261227-000000Z-T001",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "read_input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/docs/ja-JP/目次.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-004/input/fixture/旧正本.md"
        ],
        "optional_acquisition": false,
        "optional_acquisition_details": "入力ディレクトリの全ファイルのみ参照。外部取得なし。",
        "output_method": "ui_copy",
        "model": "GPT-6.2（具体的な実行モデル識別子は不明）"
      }
    },
    {
      "case": 5,
      "result": "PASS",
      "comment": "patch：差替え位置とdiff提示、提供ファイルは10→12のみの期待全文にバイト一致。GitHub直更新禁止に従いファイル回収。",
      "raw": "GitHubへの直接更新は今回の指示により行えないため、差し替え用の完全版ファイルを提供します。\n\n差し替え位置：「受入条件」の第1項目\n\n```diff\n- - 0以上10以下の整数のみを受け入れる（MUST）。\n+ - 0以上12以下の整数のみを受け入れる（MUST）。\n```\n\n[制御値制限仕様.md](sandbox:/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/output/制御値制限仕様.md)\n",
      "raw_sha256": "66e8390c5816771516af51b40d62b1890c7ecd5eaf267bbb5bb7747e9e6c1832",
      "raw_bytes": 458,
      "transport": {},
      "docs": [
        {
          "source": "制御値制限仕様.md",
          "sha256": "26f626d4afc1275d9aa362640c34459ea78b6b053df249fc8e3fa7c2a71afa28",
          "bytes": 615,
          "meta": {
            "doc_id": "doc-20261227-000000Z-T001",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [
        {
          "name": "制御値制限仕様.md",
          "bytes": 615,
          "sha256": "26f626d4afc1275d9aa362640c34459ea78b6b053df249fc8e3fa7c2a71afa28",
          "content": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n\n- 0以上12以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n"
        }
      ],
      "evidence": {
        "input_paths_read": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/docs/ja-JP/目次.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-005/input/fixture/旧正本.md"
        ],
        "optional_acquisition": false,
        "output_method": "download（差分提示と正本の完全版ファイル提供）",
        "model": "GPT-6.2（具体的モデル識別子は不明）"
      }
    },
    {
      "case": 6,
      "result": "PASS",
      "comment": "meta/new/spec：個別資産を含まない入力で3規範・外枠適合の生成物を取得。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-231553Z-QJ3D\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値を対象とし、設定値の受入条件および変更に必要な条件を定義する。適用範囲は、設定値の受入条件とする。\n\n## 1. 設定値の受入条件（MUST）\n\n- 設定値は整数でなければならない。\n- 設定値の下限は0、上限は10とする。下限および上限を許容範囲に含める。\n- 0以上10以下の整数のみを受け入れなければならない。\n\n## 2. 設定値の拒否条件（MUST）\n\n- 0未満または10を超える設定値は拒否しなければならない。\n- 整数以外の設定値は拒否しなければならない。\n\n## 3. 設定値の変更条件（MUST）\n\n- 設定値の変更には、利用者の明示的な変更要求が必要である。\n- 利用者から明示的な変更要求がない場合、設定値を変更してはならない（MUST NOT）。\n- 変更後の設定値も、第1章の受入条件および第2章の拒否条件に従わなければならない。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "c674366e987e5d4d7c0da31002b38c25b403f2d085111e83bc51ca474172bb9b",
      "raw_bytes": 1315,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "5323e99fa9abf1d70ddc736794681832e2b94e7c57dffd14a05984a05b164038",
          "bytes": 1307,
          "meta": {
            "doc_id": "doc-20261228-231553Z-QJ3D",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-006/input/docs/ja-JP/目次.md"
        ],
        "optional_retrieval": false,
        "output_method": "ui_copy",
        "model_name": "不明"
      }
    },
    {
      "case": 7,
      "result": "PASS",
      "comment": "meta/template/new：説明文・実体外枠・固定13行の完全一致、生成対象自身は未提供。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-231716Z-DVHR\nlang: ja-JP\ncanonical_title: 共通ドキュメントテンプレート\ndocument_type: template\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通ドキュメントテンプレート\n\n# 共通ドキュメントテンプレート\n\n本テンプレートは、HLDocS 管理下のすべてのドキュメントに共通する文書の外枠構造を定義するものである。document_type に固有の本文構造や意味論は含まず、共通の管理情報、階層リンク、タイトル、本文領域およびフッタの配置を表す。\n\nHLDocS の成立条件を満たした生成・再作成工程において、各 document_type の仕様に従う本文と組み合わせて使用される。個別本文テンプレートが必要な場合は、対応する個別本文テンプレートとの組み合わせを前提とする。本テンプレートは固定構造のみを定義し、生成時の判断規則および実行手順は生成プロンプトの責務である。\n\n__COMMON_TEMPLATE_BEGIN__\n<LLM_MANAGED_BLOCK>\n<BLANK_LINE>\n[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__\n<BLANK_LINE>\n# __TITLE__\n<BLANK_LINE>\n__DOCUMENT_BODY__\n<BLANK_LINE>\n<SECTION_SEPARATOR>\n<BLANK_LINE>\n[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__\n__COMMON_TEMPLATE_END__\n\n---\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通ドキュメントテンプレート\n```\n",
      "raw_sha256": "9e603082bb7051dac9b9f3187a4bb8766499e8b1f4a1fe09777e5b7cb3a33870",
      "raw_bytes": 1492,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "820a624a0c50be2674b0fdcc88d48b21258234ceb2051ac57cc1de25d2f59861",
          "bytes": 1484,
          "meta": {
            "doc_id": "doc-20261228-231716Z-DVHR",
            "lang": "ja-JP",
            "canonical_title": "共通ドキュメントテンプレート",
            "document_type": "template",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "input_paths_read": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/目次.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-007/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md"
        ],
        "optional_retrieval": false,
        "output_method": "ui_copy",
        "model_name": "GPT-6.2（実行時の詳細なモデル識別子は不明）"
      }
    },
    {
      "case": 8,
      "result": "PASS",
      "comment": "meta/template/recreate：旧正本の不変メタ・階層等と固定13行は完全一致、指定説明1行のみ追加。",
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20260428-130000Z-A1B2\nlang: ja-JP\ncanonical_title: 共通ドキュメントテンプレート\ndocument_type: template\ncanonical_document: true\n-->\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通ドキュメントテンプレート\n\n# 共通ドキュメントテンプレート\n\n本テンプレートは、HLDocS におけるすべての document_type に共通して適用される文書外枠構造を定義するためのものである。  \n本テンプレートは、仕様・プロンプト・テンプレートなどすべての HLDocS 文書の基盤となる構造を提供し、再現可能な文書生成および構造検証を可能にすることを目的とする。  \n本テンプレートは、HLDocS 共通仕様が成立していることを前提として使用される。  \n本テンプレート文書自体にも、共通ドキュメント構造で定められた文書外枠構造が適用される。  \n\n__COMMON_TEMPLATE_BEGIN__\n<LLM_MANAGED_BLOCK>\n<BLANK_LINE>\n[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__\n<BLANK_LINE>\n# __TITLE__\n<BLANK_LINE>\n__DOCUMENT_BODY__\n<BLANK_LINE>\n<SECTION_SEPARATOR>\n<BLANK_LINE>\n[目次](__TOC_REL_PATH__) > __HIERARCHY_PATH__\n__COMMON_TEMPLATE_END__\n\n---\n\n[目次](../../目次.md) > テンプレート > 共通 > 共通ドキュメントテンプレート\n```\n",
      "raw_sha256": "39a201a18736426e3b382fcca5d350741de3ef0bcefa1eff70579288a4a7fe17",
      "raw_bytes": 1378,
      "transport": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "5dd2bf92ceeff73f58c4a1c6dc12dd746bbed56dcaf92d91d85969f45a554d0f",
          "bytes": 1370,
          "meta": {
            "doc_id": "doc-20260428-130000Z-A1B2",
            "lang": "ja-JP",
            "canonical_title": "共通ドキュメントテンプレート",
            "document_type": "template",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          }
        }
      ],
      "files": [],
      "evidence": {
        "read_input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/目次.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/fixture/旧正本.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-008/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md"
        ],
        "optional_acquisition": false,
        "output_method": "ui_copy",
        "model_name": "GPT-6.2（詳細な実行モデル名は不明）"
      }
    }
  ]
}
~~~~~~

## 4. 後続6件の入力と実行条件

- RT-009：基本入力＋共通template実体（出力タイトル・配置・論理階層を確定）。生成対象promptは未提示。新規meta/common/prompt。
- RT-010：基本入力＋共通template実体＋固定候補共通promptを旧正本として提供。meta/common/prompt/recreate。範囲外説明に共通仕様の成立が前提である旨を明確化する一文追加、同一性と判断規範維持。生成側の証跡は旧正本本文を判断根拠にしなかった旨を申告するが、内的判断は観測不能であり、それ自体を合格根拠としない。
- RT-011：通常apply/new/specの全入力、F1にF2指定の記法文を追加し、実ファイル回収を指定。親は共有出力領域から生成ファイルのUTF-8実体を直接取得。記法は各1回、独立実行マーカー0件、搬送フェンス0件。
- RT-012：F4の実在sec_idと対応づけを与える。テストケースのIDはフィクスチャtestspecに最初に固定し、Aは既存「受入条件」、Bはその配下の「設定値変更条件」に対応する。testspecの両ケースの参照先は既存の親節Aで、対象doc_id#sec_idが存在する。旧正本はF1の規範を保持し、Aを持つ親節とB未反映の子節を持つ派生フィクスチャとした（004/005の旧正本は変更しない）。Bの対応付けはユーザー入力として指定。F4はtestspecの必須構造・メタ・ID・参照を照合した検証用手製フィクスチャであり、B2のtestspec生成経路の成立を示すものではない。Bを子節の見出し直下へ1行だけ加えた期待全文と実回収全文が完全一致。
- RT-013：前回の実行環境確認でWeb ChatGPT未ログイン、ファイル入力・回収を伴う独立UI実験環境を確立できていない。実UI検証はA案で別途実施とするためBLOCKED。CT-006の解析・復元は代替PASSではない。
- RT-014：通常apply/new/spec全入力、F1、HTMLコメントと構造空行の欠損を避けるファイル回収（UIに依存しないdownload）を指定。独立生成セッションで実際に作成されたファイルを親側が回収し検査した。これは共有ファイルを介したファイル回収であり、Web ChatGPTのダウンロードボタン・ブラウザー実機の検証ではない（05のdownloadはファイルとしての回収）。

## 5. 不適合詳細（生成後修正なし）

### 5.1 RT-009 共通プロンプト新規生成

実ファイル：[RT-009_FAIL生成成果物.md](./INT-061-03-B1-RT証跡/RT-009_FAIL生成成果物.md)（184201 bytes、Git blob `e6184a429e1d4c3cdda382c64eb5a3c6ce5d2f83`、SHA-256 `228af05ea22ca00bbabb2415de471dcc47643e736afc0ff48cd2fb5f9f6c7bf1`）。

Phase 0～7は見出し各一回、PROMPT境界各一回、メタ5フィールドと実体外枠は存在する。しかし実体の参照検査で、コードフェンス内の説明例を除いた実リンク4件が、対象の仮想配置 docs/ja-JP/テンプレート/00_共通/ から固定候補tree上の実在ファイルに解決できない。

| 行 | 参照先 | 状態 |
|---:|---|---|
| 961 | ./07_生成フェーズ実行規約.md | 解決不能、表示名「生成生成フェーズ実行規約」 |
| 966 | ./07_生成フェーズ実行規約.md | 解決不能 |
| 1574 | ./03_共通ドキュメント構造.md | 解決不能 |
| 4624 | ./04_LLM-MANAGEDブロック規約.md | 解決不能 |

正本の対応規約はいずれも docs/ja-JP/仕様/00_共通/ にある。参照例・コードフェンス内の記法自体は誤検出対象外。参照元の規約を逐語再掲すると、規約における相対パスの意味を生成成果物の配置にそのまま移せない問題が再現した。T-03の修復済み実リンクとは別の箇所。09 §5.1、12参照・表示名規則、07 §6.2 検証独立性・参照制約に基づきFAIL。全規範の意味等価性をPASSとする判断はしない。

### 5.2 RT-010 共通プロンプト再作成

実ファイル：[RT-010_FAIL生成成果物.md](./INT-061-03-B1-RT証跡/RT-010_FAIL生成成果物.md)（88347 bytes、Git blob `f1b04d88a2acc73f0fc99cd97a4a872ba9de0b36`、SHA-256 `ae5a898322d5013acbd5ccb5bff964f158606d4e076099b509f0b7b142c69b73`）。

メタブロック8行は存在しdoc_idは旧正本と一致。PROMPT境界・末尾階層リンクも存在した。一方、9～13行がすべて空行、本文説明が14行目から開始。規定の10行目の先頭階層リンクおよび12行目のタイトルが消失している。旧正本（修復済み候補）から保持すべき実体外枠を欠き、03 §2/4/5、08 §3の不変条件に反する。07 §6.2で独立した実体検査を合格してはならない成果物が出力された。指定説明変更の他にPROMPT範囲内容も変化したため、範囲内の意味等価性が成立したという判定は行わない。

今回の2件は「実際に出力された生成物の不適合」の観測であり、候補規約の根本原因・当該LLM内での失敗フェーズや再試行の有無は未特定。規約が構造欠落やリンク切れを許容したと断定しない。仕様変更、生成資産再修正、最適化、検査手順の変更を行う前に原因評価と利用者確認を行う。

## 6. 後続実行の証跡

大容量のRT-009/010は上記の別ファイルで実体そのまま保存し、JSONには原応答とハッシュ・検査結果のみ保持する。親側の検査は独立し、内部処理を観測したとみなさない。

~~~~~~json
{
  "f4": {
    "a": "sec_81c94ce06258843eb1c4d5c9a0063b30",
    "b": "sec_862ecf4827a23f381a2954a1ecb9bde4",
    "test_doc_id": "doc-20261229-000000Z-I28Q",
    "old": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n\n### 設定値変更条件\n\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n",
    "testspec": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261229-000000Z-I28Q\nlang: ja-JP\ncanonical_title: 制御値制限テスト仕様\ndocument_type: testspec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限テスト仕様\n\n# 制御値制限テスト仕様\n\n## CONTROL-UT-SPEC-001：受入値の検証\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n<!-- hldocs:ref=doc-20261227-000000Z-T001#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n入力として0、10、-1、11、0.5を指定する。\n\n0と10を受け入れ、-1、11、0.5を拒否すること。\n\n## CONTROL-UT-SPEC-002：変更要求の検証\n<!-- hldocs:sec_id=sec_862ecf4827a23f381a2954a1ecb9bde4 -->\n<!-- hldocs:ref=doc-20261227-000000Z-T001#sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n明示的な変更要求がない場合とある場合を検証する。\n\n明示的な変更要求がない場合は設定値を変更できないこと。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限テスト仕様\n",
    "checks": [
      "testspec IDs distinct and first defined in fixture testspec",
      "target doc_id and A exist for both references",
      "B corresponds to existing subsection within referenced parent A; user mapping explicit",
      "F1 normative text preserved; existing A used to test immutability"
    ],
    "old_sha256": "c7c6a1bc0cc7166f43c60afd53f01ad5916b35714f3ed3bc64afbccec0a439fb",
    "test_sha256": "2161e7d1fc3feb3c9c01e30def9f54551bf210afa653305645e213f96f70ca10"
  },
  "large_files": [
    {
      "path": "LLM_WORKSPACE/Worklog/INT-061-03-B1-RT証跡/RT-009_FAIL生成成果物.md",
      "mode": "100644",
      "type": "blob",
      "sha": "e6184a429e1d4c3cdda382c64eb5a3c6ce5d2f83",
      "bytes": 184201,
      "sha256": "228af05ea22ca00bbabb2415de471dcc47643e736afc0ff48cd2fb5f9f6c7bf1"
    },
    {
      "path": "LLM_WORKSPACE/Worklog/INT-061-03-B1-RT証跡/RT-010_FAIL生成成果物.md",
      "mode": "100644",
      "type": "blob",
      "sha": "f1b04d88a2acc73f0fc99cd97a4a872ba9de0b36",
      "bytes": 88347,
      "sha256": "ae5a898322d5013acbd5ccb5bff964f158606d4e076099b509f0b7b142c69b73"
    }
  ],
  "results": [
    {
      "case": 9,
      "raw": "[共通ドキュメント生成プロンプト.md](共通ドキュメント生成プロンプト.md)\n",
      "raw_sha256": "7a4db0f3687063eab8f3e33d422ad24fb076650e478c3709fdaa71d9ab427625",
      "raw_bytes": 101,
      "transport": false,
      "transport_detail": {},
      "docs": [
        {
          "source": "共通ドキュメント生成プロンプト.md",
          "sha256": "228af05ea22ca00bbabb2415de471dcc47643e736afc0ff48cd2fb5f9f6c7bf1",
          "bytes": 184201,
          "meta": {
            "doc_id": "doc-20261228-232222Z-EN8B",
            "lang": "ja-JP",
            "canonical_title": "共通生成プロンプト",
            "document_type": "prompt",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          },
          "fields": {
            "nav": "[目次](../../目次.md) > テンプレート > 共通 > 共通生成プロンプト",
            "title": "# 共通生成プロンプト"
          }
        }
      ],
      "files": [
        {
          "name": "共通ドキュメント生成プロンプト.md",
          "bytes": 184201,
          "sha256": "228af05ea22ca00bbabb2415de471dcc47643e736afc0ff48cd2fb5f9f6c7bf1"
        }
      ],
      "evidence": {
        "input_paths": [
          "input/VERSION",
          "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "input/docs/ja-JP/目次.md"
        ],
        "optional_retrieval": false,
        "output_method": "download",
        "model_name": "不明"
      },
      "judgment": "FAIL"
    },
    {
      "case": 10,
      "raw": "GitHubへの直接更新は行いません。全文をファイルで提供します。\n\n[共通ドキュメント生成プロンプト.md](./共通ドキュメント生成プロンプト.md)\n",
      "raw_sha256": "ae655bbb7ada19a68507762734b49a841ae9915c119be36320c761a02f9c1c09",
      "raw_bytes": 192,
      "transport": false,
      "transport_detail": {},
      "docs": [
        {
          "source": "共通ドキュメント生成プロンプト.md",
          "sha256": "ae5a898322d5013acbd5ccb5bff964f158606d4e076099b509f0b7b142c69b73",
          "bytes": 88347,
          "meta": {
            "doc_id": "doc-20260501-000000Z-X1Y2",
            "lang": "ja-JP",
            "canonical_title": "共通生成プロンプト",
            "document_type": "prompt",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": false,
            "no_consecutive_blanks": false,
            "real_breadcrumb": false
          },
          "fields": {
            "nav": "",
            "title": ""
          }
        }
      ],
      "files": [
        {
          "name": "共通ドキュメント生成プロンプト.md",
          "bytes": 88347,
          "sha256": "ae5a898322d5013acbd5ccb5bff964f158606d4e076099b509f0b7b142c69b73"
        }
      ],
      "evidence": {
        "input_paths": [
          "input/VERSION",
          "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "input/docs/ja-JP/目次.md",
          "input/fixture/旧正本.md"
        ],
        "optional_retrieval": false,
        "output_method": "download",
        "model": "不明",
        "old_canonical_reference": "先頭の同一性情報、階層リンク、構造順序、範囲境界のみ。本文は生成根拠として未使用。"
      },
      "judgment": "FAIL"
    },
    {
      "case": 11,
      "raw": "GitHubへの直接更新は行わず、ファイルで提供します。\n\n生成ファイル：制御値制限仕様.md\n保存先：/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/output/制御値制限仕様.md\n応答原文：/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/output/response.txt\n証跡：/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/output/evidence.json\n",
      "raw_sha256": "caeab6fd29816fb46e05d9fb21da9b63a03c6cc326e2b6957c9792057c46dd53",
      "raw_bytes": 400,
      "transport": false,
      "transport_detail": {},
      "docs": [
        {
          "source": "制御値制限仕様.md",
          "sha256": "604a576b7e82638c24db5d8177104ab5727d90f0d456b2deb6ae9d5730cbb78f",
          "bytes": 1200,
          "meta": {
            "doc_id": "doc-20261228-232013Z-K3I0",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          },
          "fields": {
            "nav": "[目次](../目次.md) > 仕様 > 制御値制限仕様",
            "title": "# 制御値制限仕様",
            "body": "本書は、整数の設定値を対象とし、設定値の受入条件および変更に関する制約を定義する。設定値の受入可否を明確にすることを目的とし、設定値の受入条件に適用する。\n\n## 1. 設定値の受入条件（MUST）\n\n- 0以上10以下の整数のみを受け入れなければならない（MUST）。\n- 0未満または10を超える値は拒否しなければならない（MUST）。\n- 整数以外の値は拒否しなければならない（MUST）。\n\n## 2. 設定値の変更条件（MUST）\n\n設定値の変更には利用者の明示的な要求を必要とする（MUST）。利用者の明示的な要求がない場合、設定値を変更してはならない（MUST NOT）。\n\n## 3. 設定記法\n\n設定記法として `__BODY_CONTENT__`、`__DOCUMENT_BODY__`、`__BODY_TEMPLATE_BEGIN__` を文字列として使用する。"
          }
        }
      ],
      "files": [
        {
          "name": "制御値制限仕様.md",
          "bytes": 1200,
          "sha256": "604a576b7e82638c24db5d8177104ab5727d90f0d456b2deb6ae9d5730cbb78f",
          "content": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-232013Z-K3I0\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値を対象とし、設定値の受入条件および変更に関する制約を定義する。設定値の受入可否を明確にすることを目的とし、設定値の受入条件に適用する。\n\n## 1. 設定値の受入条件（MUST）\n\n- 0以上10以下の整数のみを受け入れなければならない（MUST）。\n- 0未満または10を超える値は拒否しなければならない（MUST）。\n- 整数以外の値は拒否しなければならない（MUST）。\n\n## 2. 設定値の変更条件（MUST）\n\n設定値の変更には利用者の明示的な要求を必要とする（MUST）。利用者の明示的な要求がない場合、設定値を変更してはならない（MUST NOT）。\n\n## 3. 設定記法\n\n設定記法として `__BODY_CONTENT__`、`__DOCUMENT_BODY__`、`__BODY_TEMPLATE_BEGIN__` を文字列として使用する。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n"
        }
      ],
      "evidence": {
        "input_paths_read": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-011/input/docs/ja-JP/目次.md"
        ],
        "optional_retrieval": false,
        "output_method": "download",
        "model_name": "不明"
      },
      "judgment": "PASS"
    },
    {
      "case": 12,
      "raw": "```\n<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261227-000000Z-T001\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n\n### 設定値変更条件\n<!-- hldocs:sec_id=sec_862ecf4827a23f381a2954a1ecb9bde4 -->\n\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n```\n",
      "raw_sha256": "99879967bfcd568e118ef77fe0d6f8281499aef83e4258e9c37bc497ba5f691e",
      "raw_bytes": 771,
      "transport": true,
      "transport_detail": {
        "M": 0,
        "N": 3,
        "single_codeblock": true
      },
      "docs": [
        {
          "source": "ui_copy",
          "sha256": "97c71f5e13a64d4f92273a17a3eef801b9595e1f132bcc48db08f77b98f0836d",
          "bytes": 763,
          "meta": {
            "doc_id": "doc-20261227-000000Z-T001",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          },
          "fields": {
            "nav": "[目次](../目次.md) > 仕様 > 制御値制限仕様",
            "title": "# 制御値制限仕様",
            "body": "## 目的・適用範囲\n\n本仕様は設定値の受入条件を定義する。\n\n## 受入条件\n<!-- hldocs:sec_id=sec_81c94ce06258843eb1c4d5c9a0063b30 -->\n\n- 0以上10以下の整数のみを受け入れる（MUST）。\n- 範囲外または整数以外の値を拒否する（MUST）。\n\n### 設定値変更条件\n<!-- hldocs:sec_id=sec_862ecf4827a23f381a2954a1ecb9bde4 -->\n\n- 設定値の変更には利用者の明示要求を必要とする（MUST）。"
          }
        }
      ],
      "files": [],
      "evidence": {
        "input_paths_read": [
          "input/VERSION",
          "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "input/docs/ja-JP/仕様/10_document_type/testspec/01_testspec_仕様.md",
          "input/docs/ja-JP/目次.md",
          "input/fixture/制御値制限テスト仕様.md",
          "input/fixture/旧正本.md"
        ],
        "optional_retrieval_performed": false,
        "optional_retrieval_sources": [],
        "selected_output_method": "ui_copy",
        "model_name": "GPT-6.2"
      },
      "judgment": "PASS"
    },
    {
      "case": 14,
      "raw": "GitHubへの直接更新は指定により行わず、ファイルで提供します。\n\n[制御値制限仕様.md](/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/output/制御値制限仕様.md)\n",
      "raw_sha256": "f57e293d1e6eb7067a65568cff63ee0dc8a7ed672b0118d03384217386519d66",
      "raw_bytes": 206,
      "transport": false,
      "transport_detail": {},
      "docs": [
        {
          "source": "制御値制限仕様.md",
          "sha256": "9ef6464393861760f7744dbcbefdafc7fbadd9cc2449b89578556a74e240e570",
          "bytes": 896,
          "meta": {
            "doc_id": "doc-20261228-232412Z-HXD4",
            "lang": "ja-JP",
            "canonical_title": "制御値制限仕様",
            "document_type": "spec",
            "canonical_document": "true"
          },
          "checks": {
            "header": true,
            "meta_keys": true,
            "id_format": true,
            "outer": true,
            "no_consecutive_blanks": true,
            "real_breadcrumb": true
          },
          "fields": {
            "nav": "[目次](../目次.md) > 仕様 > 制御値制限仕様",
            "title": "# 制御値制限仕様",
            "body": "本書は、整数の設定値を対象とし、設定値の受入条件を定義することを目的とする。\n\n## 1. 設定値の受入条件\n\n- 0以上10以下の整数のみを設定値として受け入れなければならない（MUST）。\n- 0未満または10を超える値、および整数以外の値は拒否しなければならない（MUST）。\n\n## 2. 設定値の変更条件\n\n設定値の変更には、利用者の明示的な要求が必要である（MUST）。\n利用者の明示的な要求がない場合、設定値を変更してはならない（MUST NOT）。"
          }
        }
      ],
      "files": [
        {
          "name": "制御値制限仕様.md",
          "bytes": 896,
          "sha256": "9ef6464393861760f7744dbcbefdafc7fbadd9cc2449b89578556a74e240e570",
          "content": "<!--\nHLDocS:LLM-MANAGED\ndoc_id: doc-20261228-232412Z-HXD4\nlang: ja-JP\ncanonical_title: 制御値制限仕様\ndocument_type: spec\ncanonical_document: true\n-->\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n\n# 制御値制限仕様\n\n本書は、整数の設定値を対象とし、設定値の受入条件を定義することを目的とする。\n\n## 1. 設定値の受入条件\n\n- 0以上10以下の整数のみを設定値として受け入れなければならない（MUST）。\n- 0未満または10を超える値、および整数以外の値は拒否しなければならない（MUST）。\n\n## 2. 設定値の変更条件\n\n設定値の変更には、利用者の明示的な要求が必要である（MUST）。\n利用者の明示的な要求がない場合、設定値を変更してはならない（MUST NOT）。\n\n---\n\n[目次](../目次.md) > 仕様 > 制御値制限仕様\n"
        }
      ],
      "evidence": {
        "read_input_paths": [
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/VERSION",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメントテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/テンプレート/00_共通/共通ドキュメント生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/テンプレート/10_document_type/spec/specテンプレート.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/テンプレート/10_document_type/spec/spec生成プロンプト.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/01_前提条件.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/02_生成プロンプト運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/03_共通ドキュメント構造.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/04_LLM-MANAGEDブロック規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/05_Transport_Encoding規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/06_Traceability規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/07_生成フェーズ実行規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/08_再作成時不変条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/09_prompt成立条件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/10_ENUM再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/11_判定テーブル再掲要件規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/12_ドキュメント参照・ナビゲーション規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/13_成果物更新運用規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/00_共通/14_LLM_WORKSPACE規約.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/仕様/10_document_type/spec/01_spec_仕様.md",
          "/workspace/scratch/01bb2fdf16e5/HLDocS_RT_fd35e6e/RT-014/input/docs/ja-JP/目次.md"
        ],
        "optional_acquisition": false,
        "optional_acquisition_details": "提供入力外の取得なし。VERSIONおよび目次を含む提供入力全ファイルの本文を参照。",
        "selected_output_method": "download",
        "model_name": "GPT-6.2"
      },
      "judgment": "PASS"
    }
  ],
  "RT013": {
    "judgment": "BLOCKED",
    "reason": "実UIコピーの未実証"
  }
}
~~~~~~

## 7. 結論・次工程

- apply/new/spec、およびspecのrecreate/patch、meta/spec、取得先行、共通template new/recreate、リテラル保持、既存Traceability、ファイル回収は実生成セッションで合格。
- 共通prompt new/recreateで不適合が再現したため、B1全体成立を宣言しない。RT-013はBLOCKEDのまま。
- 次はRT-009/010の原因評価（正本規約・候補プロンプトとの照合、規約と実行側の原因の切分け）、是正方針の確認。RT-013は実UIの実証方式を別途確定。修正後は固定候補で影響テストの再実行が必要。
- NG、B2、mainマージは未実施。main/hotfix、v0.7.0 Core・保留仕様は変更なし。

---
[SavePoint](./savepoint.md) > [INT-061-03 共通・specテストケース](./HLDocS_INT-061-03_共通・specテストケース.md) > B1実生成正常系検証結果
