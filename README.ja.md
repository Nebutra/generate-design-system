<div align="center">

# generate-design-system

**根拠を入力し、実装可能なシステムを出力する。**

プロダクトの文脈、ユーザーの意図、実装上の制約、既存のビジュアル資産を基に、人間と Agent の双方が実際に利用できる、完全でプロフェッショナルな Design System を構築します。

[![Agent Skill](https://img.shields.io/badge/agent%20skill-Codex%20%7C%20Claude%20Code-176F70?style=flat-square)](#インストール)
[![Tokens](https://img.shields.io/badge/tokens-DTCG%20compatible-E8A85F?style=flat-square)](references/delivery-contract.md)
[![Python](https://img.shields.io/badge/tools-Python%203%20stdlib-344144?style=flat-square)](scripts/)
[![License](https://img.shields.io/badge/license-MIT-68D2A3?style=flat-square)](LICENSE)

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語**

</div>

---

![このスキルを使用して制作した Carina Design System Explorer](docs/assets/carina-design-system.png)

## このスキルが必要な理由

「Design System を作る」という依頼の多くは、次のどちらかの不完全な成果物で止まります。

- 見た目は美しいものの、信頼できる Token、状態定義、実装アダプター、テストがない。
- JSON の Token はあるものの、実際のプロダクト、インタラクション、ビジュアル上の判断が証明されていない。

このスキルは、Agent に本物のデザインシステムチームと同じ進め方を要求します。最初にプロダクトを読み、必要な納品物を宣言し、単一の Token ソースを構築し、コンポーネントの振る舞いを設計します。そのうえで、操作可能な Explorer と代表的なプロダクト Demo を制作し、対象の技術スタックへ統合し、実際に納品したものを検証します。

固定の配色、好みのフォント、既定の SaaS レイアウト、過去プロジェクトのブランド表現を次の案件へ持ち込みません。各システムは、そのプロダクト固有のユーザー、ワークフロー、プラットフォーム、言語、実装環境に適合しなければなりません。

## 標準的な納品物

実際の構成はプロジェクトごとに選択します。ポータブルな Web Design System の代表的な構成は次のとおりです。

| レイヤー | 納品物 |
| --- | --- |
| システム仕様 | `DESIGN.md`、設計原則、トーン、根拠の境界、禁止事項 |
| 色彩の根拠 | `COLOR-SCIENCE.md`、知覚色彩の手法、セマンティックな役割、コントラスト検証 |
| Single Source of Truth | DTCG 互換の `design-tokens.json` |
| Web 向け出力 | `variables.css`、Tailwind v4 `@theme`、型付き Theme オブジェクト |
| プロダクト実証 | 操作可能な `design-system.html` と代表的な `demo.html` |
| Agent 向け契約 | 実際に簡潔な Compact 版と、完全な Extended 版 |
| エコシステム連携 | Astryx、React、SwiftUI、Android、Flutter、各種ネイティブリソースなど、必要なもののみ |
| アセット | フォント、ライセンス、画像、生成済みデータ |
| 品質証拠 | JSON、Token、アクセシビリティ、ブラウザ、レスポンシブ、フォント、アダプターの検証結果 |

完全性とは、機械的にすべてのファイルを増やすことではありません。各項目を `required`、`optional`、`not applicable`、`external handoff` のいずれかに分類し、省略する場合は理由を示します。

## ワークフロー

```mermaid
flowchart LR
    A[プロジェクトの根拠<br/>ユーザーの意図] --> B[納品契約]
    B --> C[設計方針<br/>Foundations]
    C --> D[単一の Token ソース]
    D --> E[コンポーネント<br/>状態と振る舞い]
    E --> F[Explorer<br/>プロダクト Demo]
    F --> G[フレームワーク<br/>プラットフォーム連携]
    G --> H[コード、ブラウザ<br/>アクセシビリティ検証]
    H -->|問題を発見| C
    H --> I[正直なハンドオフ]
```

## インストール

### Codex

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/.codex/skills/generate-design-system
```

### Claude Code

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/.claude/skills/generate-design-system
```

### 複数 Agent で共有する場合

```bash
git clone https://github.com/Nebutra/generate-design-system.git ~/workspace/share/skills/generate-design-system
ln -s ~/workspace/share/skills/generate-design-system ~/.agents/skills/generate-design-system
```

## 60 秒で開始

Agent セッション内で次のように依頼します。

```text
$generate-design-system を使用してこのリポジトリを調査し、
プロダクトとユーザーに適した、完全で本番利用可能な Design System を納品してください。
```

既存システムを再設計する場合：

```text
$generate-design-system を使用して現在の UI を監査し、機能している部分を残し、
問題のある部分を置き換え、Token・コード・ドキュメント・Demo の不整合なく移行してください。
```

ポータブルな納品フォルダーを作る場合：

```text
$generate-design-system を使用して DESIGN.md、DTCG Token、CSS Variables、
Tailwind v4 Theme、Compact/Extended、操作可能な Explorer、代表的な Demo を作成してください。
該当しない項目は理由とともに明記してください。
```

## 内蔵ツール

### 未知のプロジェクトをスキャンする

```bash
python3 scripts/scan_design_context.py /path/to/project
```

スキャナーは、デザインファイル、アセット、Manifest、フレームワーク、Token、Theme、アクセシビリティ関連の兆候を収集します。これは調査の出発点であり、プロダクトを実際に読む作業の代わりではありません。

### ポータブルな納品物を検証する

```bash
python3 scripts/validate_delivery.py ./design-system \
  --require-tailwind \
  --require-demo \
  --require-compact-extended \
  --require-adapter astryx
```

検証ツールは、必須ファイル、JSON、DTCG Token、HTML のローカル参照、Compact/Extended の整合性、コピー・ダウンロード・フォーカス操作、仮テキスト、フォントとライセンスを確認します。

## リポジトリ構成

```text
SKILL.md                         Agent が読み込むワークフローと制約
agents/openai.yaml               Codex UI メタデータ
references/delivery-contract.md  納品物一覧と適用ルール
references/design-method.md      根拠に基づく設計判断体系
references/validation.md         本番品質とハンドオフの検証基準
scripts/scan_design_context.py   プロジェクト文脈スキャナー
scripts/validate_delivery.py     ポータブル納品物バリデーター
tests/test_tools.py              決定論的なツールテスト
```

## 品質基準

このスキルは次のような成果物を明確に拒否します。

- 関係のないプロジェクトから配色、フォント、比喩、レイアウトをコピーすること。
- 紫と青のグラデーション、Glassmorphism、装飾的な光球、カードを過剰に並べた SaaS UI を既定値にすること。
- JSON、CSS、Tailwind、各種アダプター、ドキュメントの Token が静かに不一致になること。
- 多言語プロダクトで CJK や混植の設計を無視すること。
- ユーザー調査、アクセシビリティ適合、フォントライセンス、互換性検証を捏造すること。
- TODO、動かないダウンロード、偽のインタラクション、ライセンス不足、古いアセット、不完全な状態を残すこと。
- ユーザーが実ファイルを求めているのに、計画だけで終了すること。

## 実証

上のスクリーンショットは、このスキルの契約を使って制作した実際の Carina Design System です。Compact/Extended、操作可能な Explorer、プロダクト Demo、CSS Variables、Tailwind v4、Astryx、ローカルフォントとライセンスを含むポータブルな納品物として、内蔵バリデーターを通過しています。

目的は、すべてのプロジェクトを Carina のような見た目にすることではありません。どのプロジェクトにも、同じ水準で完全かつ検証可能で、実装に使える設計上の証拠を残すことです。

## ライセンス

MIT。詳細は [LICENSE](LICENSE) を参照してください。
