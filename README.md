# my-codex-rules

Codex で使用する共通ルール、再利用可能なスキルと、Beads を使ったプロジェクト初期セットアップを配布する個人向けルール集です。

Codex は共通の指示を `$CODEX_HOME/AGENTS.md`、再利用可能な手順を `$HOME/.agents/skills` から読み込みます。このリポジトリは両方をグローバル領域へ導入し、プロジェクトごとの初期設定は配布用の `.prompts/INIT.md` から開始します。

## 使い方

フェーズ 1 では端末を設定します。初回導入とルール更新時に実行します。フェーズ 2 ではプロジェクトごとの初期設定を行います。

### フェーズ 1: グローバルの初回セットアップ

1. 本リポジトリを clone する
2. `codex`、`bd`、`jq`、Python 3.8 以降が使えることを確認する
3. `$CODEX_HOME` に非空の `AGENTS.override.md` がないことを確認する
4. clone したディレクトリで、OS に合うセットアップを実行する
5. Codex で `/hooks` を開き、追加されたフックを確認して信頼する
6. Codex を再起動する

```powershell
git clone https://github.com/AllegroMoltoV/my-codex-rules.git
cd my-codex-rules
pwsh -NoProfile -File scripts/setup-beads.ps1
```

macOS では PowerShell を追加せず、POSIX シェル版を使います。5 つのスキルはリポジトリへのシンボリックリンクで配置します。共通ルールは、PC 固有ルールがなければリンク、あれば結合した通常ファイルとして配置します。

```bash
git clone https://github.com/AllegroMoltoV/my-codex-rules.git
cd my-codex-rules
bash scripts/setup-beads.sh
```

セットアップは、共通ルール、5 つのスキル、Auto-review、Beads の Codex 統合、規約フック、記録漏れ通知フックをグローバル領域へ導入します。既存の Codex 設定は先にバックアップします。`bd`、`jq`、Python は導入しません。見つからない場合は変更前に中止します。

非空の `$CODEX_HOME/AGENTS.override.md` がある場合、Codex は同じ階層の `AGENTS.md` を読み込みません。セットアップは無効な導入を成功扱いにせず、設定変更前に停止します。override の内容を共通ルールへ統合する、または一時的に退避してから再実行してください。0 バイトの override は Codex が読み飛ばすため停止対象ではありません。

### PC 固有ルールの追加

この PC だけで使うルールが必要な場合は、`$CODEX_HOME/AGENTS.local.md` を UTF-8 で作成します。`CODEX_HOME` が未設定の場合は `~/.codex/AGENTS.local.md` です。リポジトリの共通原本や生成済みの `AGENTS.md` へ個人のルールを直接追記せず、この原本を編集してください。

```markdown
# AGENTS.local.md

このPCでのみ使用するルールを記載します。
```

作成・変更後は、フェーズ 1 と同じ OS 別セットアップを実行し、新しい Codex セッションを開始します。Windows でも macOS でも、共通ルールの後ろに PC 固有ルールを追加して `$CODEX_HOME/AGENTS.md` へ配置します。既存の `AGENTS.local.md` の内容は変更しません。別の PC で使い始める場合も、同じ場所へ必要な原本を置いて標準セットアップを実行します。

PC 固有ルールを解除する場合は、`AGENTS.local.md` を空にする、または別名へ退避してから同じセットアップを再実行します。共通ルールだけの状態へ戻ります。

`AGENTS.local.md` はこのリポジトリのセットアップが読む原本であり、Codex が標準で自動検出する名前ではありません。Codex は配置済みの `AGENTS.md` を読みます。`AGENTS.override.md` は同じ階層の `AGENTS.md` を置き換えるため、追加ルールの保存先には使いません。詳細は [OpenAI の読込み仕様](https://developers.openai.com/ja-JP/docs/agent-configuration/agents-md) を参照してください。

### フェーズ 2: プロジェクトのセットアップ

1. プロジェクト用のディレクトリを作る
2. 本リポジトリの `.prompts/INIT.md` を、プロジェクトの `.prompts/INIT.md` へコピーする
3. コピーした INIT に要件、前提条件と制約、完了条件を書く
4. そのプロジェクトで Codex を起動し、`$project-bootstrap を使って .prompts/INIT.md を実行してください`と依頼する

`$project-bootstrap` が Git、除外設定、作業用ディレクトリ、文書索引、Beads を初期設定します。調査レポートと保存用ログは `.reports/`、索引は `.reports/INDEX.md` に置きます。書込み前に実際の Git 除外を確認します。既存プロジェクトの追跡済みレポートは、内容を保全してから追跡を外す必要があります。その後、要件に関係する現状を調査し、計画が必要な作業、複数セッションへまたがる作業、依存関係、ブロッカー、後続課題を Beads へ登録します。このスキルは状態を変更するため暗黙起動を無効にしています。Codex への依頼文に `$project-bootstrap` を含める必要があり、INIT 内の記載だけでは明示起動になりません。

`workspace-write` でも `.git/info/exclude` が保護される場合があります。その場合、Codex は対象プロジェクトと bootstrap コマンドに限定して権限昇格を求めます。拒否された場合は除外設定を未完了として報告し、サンドボックス全体を無効にしません。

共通 `AGENTS.md` と INIT はプロジェクト初期設定で生成しません。共通ルールはグローバル領域から読み込み、INIT はユーザーが配布元からコピーしたファイルをそのまま使います。

## 内容物

| パス | 内容 |
|---|---|
| `rules/AGENTS.md` | グローバルへ導入する共通ルールの原本 |
| `.prompts/INIT.md` | プロジェクトへ手動でコピーする要件シート |
| `skills/project-bootstrap/` | INIT から呼び出すプロジェクト初期セットアップスキル |
| `skills/japanese-technical-writing/` | README、設計書、報告書などの日本語技術文書を作成、改稿するスキル |
| `skills/technical-blog-writing/` | 技術ブログの執筆戦略、初稿、改稿、校正に使うスキル |
| `skills/project-planning/` | 計画の作成・保存、反証、手順の見直し、承認に使うスキル |
| `skills/software-test/` | テストの対象、アクセス権限の境界、フィクスチャ、テストランナー移行の検証を定めるスキル |
| `scripts/setup-beads.ps1` | 共通ルール、スキル、Beads 統合、通知フックの導入 |
| `scripts/setup-beads.sh` | macOS 向けの標準セットアップ。PC 固有ルールの結合にも対応 |
| `scripts/setup-local-rules.sh` | macOS 標準セットアップから呼ぶルール結合処理 |
| `scripts/hooks/` | コマンド規約、Markdown 表記の検査と公式 Beads フックの呼出し |
| `scripts/manage-hooks.py` | 両 OS で共通のフック登録・解除 |
| `scripts/beads-stop-nudge.sh` | macOS 向けの記録漏れ通知フック |
| `scripts/teardown-beads.ps1` | 管理要素の削除または導入前バックアップの復元 |
| `scripts/verify-beads.ps1` | 一時的な利用者領域を使う隔離検証 |
| `exclude` | 対象プロジェクトの `.git/info/exclude` へ追加する設定 |

## 規約フック

標準セットアップが `PreToolUse` の `Bash` と `PostToolUse` の `apply_patch` に検査を登録します。フックを信頼した新しい Codex セッションから有効です。[Codex のフック仕様](https://learn.chatgpt.com/docs/hooks)

- コマンドガードは、先頭の単純な `git -C` と `cd <dir> &&` を実行前に止め、実行ツールの作業ディレクトリ指定を案内します。文字列引数をコマンドとして扱いません。後続コマンド、コマンド置換、複雑なシェル構文は文章の規則で確認します。
- Markdown 検査は `docs/`、`rules/`、`skills/` とルートの README、CONTRIBUTING、CHANGELOG、DESIGN、ARCHITECTURE、SPEC、PLAN 系の `.md` を対象にします。`apply_patch` で追加した行と編集後の文書を照合し、本文の全角かっこ、全角コロン、日本語に隣接するダブルクオートを通知します。編集成功結果を維持するため、終了コード 0 と追加コンテキストを返します。
- コードフェンス、インラインコード、字下げコード、フロントマター、引用ブロック、隠しディレクトリ、作業領域外、対応箇所を一意に特定できない編集は検査しません。`.prompts/` の文案も対象外です。フックの範囲外にある文書とシェル経由の編集にも、適用対象の文章規則は引き続き適用します。

Python の実行ファイル名が異なる場合、macOS では `PYTHON_COMMAND`、PowerShell では `-PythonCommand` で指定できます。未導入の場合は設定変更前に停止します。既存フックを保持し、管理対象だけを更新します。PowerShell 版の通常取り消しでは規約フックの登録を解除し、配置後に変更されていないスクリプトだけを削除します。

Beads の公式フックを呼ぶ子プロセスでは、`BD_NO_GIT_OPS` が未設定の場合だけ `false` を設定します。明示済みの値と公式の出力・終了状態を保持します。公式統合のコンテキスト注入と圧縮対応は再実装しません。この既定値はフックの子プロセスだけに適用し、通常のシェルで実行する `bd` の設定は変更しません。プロジェクトの初期セットアップでは従来どおり `bd config set no-git-ops false` を実行します。コミットと push の承認条件は共通ルールに従います。

## 補足

本リポジトリの更新直後に初回と同じ OS 別セットアップを実行し、新しい Codex セッションを開始してください。macOS で共通ルールをリンクしている場合、`git pull` で共通ルールが更新されても、新しいスキルのリンクはセットアップまで作成されません。PC 固有ルールがある場合も、生成済みの `AGENTS.md` を更新するためにセットアップが必要です。

Windows:

```powershell
git pull --ff-only
pwsh -NoProfile -File scripts/setup-beads.ps1
```

macOS:

```bash
git pull --ff-only
bash scripts/setup-beads.sh
```

PowerShell 版は、導入後に出力の `AGENTS.md` やスキルが直接変更されていれば、上書きせず中止します。macOS 版も管理対象と確認できない `AGENTS.md` を上書きしません。生成済みファイルではなく、共通原本または PC 固有原本を編集してください。pull が未コミット変更のために停止した場合は、その変更を保全し、採用する内容を決めてから統合します。

`approval_policy` が未設定なら `on-request`、`approvals_reviewer` が未設定なら `auto_review` を利用者の `config.toml` へ追加します。既存値は上書きせず、Auto-review が有効にならない可能性を警告します。設定は新しい Codex セッションから有効です。Auto-review は承認対象の操作を別の審査エージェントへ送り、追加のモデル呼び出しを使います。高危険度操作、組織の管理方針、プロジェクト固有設定、サンドボックスの保護範囲を上書きする機能ではありません。

計画、引き継ぎ、作業記憶は Beads に集約します。複数セッションへまたがる作業では、親課題に現在の計画と決定事項、各課題に現在地を記録します。継続して必要な知見は `bd remember` に保存します。確定、仮決め、未決定と、確定させる条件・時点・判断主体を区別します。相談は会話内で行い、合意の内容と理由は Codex が記録します。Claude Code の auto memory、Codex の `AGENTS.md`、`.prompts/PLANS` や `.prompts/DISCUSSIONS` へ同じ情報を重複して保存しません。

このリポジトリも Beads で管理します。`.beads-optout` は置かず、計画、実行状態、ブロッカーを Beads に記録します。`.beads/` は進捗データを含むため、取り消し処理や一時ファイル削除の対象にしません。

通常の取り消しでは共通ルールと Codex 設定を残します。計画作成に必要な `project-planning` と `japanese-technical-writing` も残します。Beads 統合、規約・通知フック、残りの 3 つのスキルを削除するには、次を実行します。

```powershell
pwsh -NoProfile -File scripts/teardown-beads.ps1
```

導入前の `AGENTS.md`、`hooks.json`、`config.toml` を復元する場合は `-Restore` を付けます。セットアップ後に加えた変更も失われるため注意してください。

```powershell
pwsh -NoProfile -File scripts/teardown-beads.ps1 -Restore
```

Git 管理下の `.prompts/INIT.md` だけを更新します。計画と合意は Beads に記録し、調査報告と保存用ログは除外済みの `.reports/` に置き、`.reports/INDEX.md` に所在を記録します。個人用または公開前の資料は `.appendix`、生の実行ログは `.logs` に置きます。公開用の `.prompts` 配下へ混在させません。

`.prompts/DRAFT/` の文案、`.tmp/` の一時ファイル、`.logs/` のログは、各ディレクトリ直下にフラットに置きます。ファイル名の接頭辞は `yyyymmddnn` とし、同じ日付・同じディレクトリ内で `nn` を `01` から順に増やします。

Windows では PowerShell 7 以降を、macOS では POSIX シェルを使います。セットアップスクリプトは `codex`、`bd`、`jq`、Python 3.8 以降の存在を確認します。

## 開発時の検証

```powershell
pwsh -NoProfile -File tests/run.ps1
pwsh -NoProfile -File scripts/verify-beads.ps1
```

macOS 向けの標準セットアップは次で検証できます。

```bash
bash tests/ShellSetup.Tests.sh
python3 -B -m unittest discover -s tests -p 'test_*.py'
```

隔離検証は一時的な `HOME` と `CODEX_HOME` を使い、実際のグローバル環境を変更しません。PowerShell のテストは PowerShell 7 が必要です。ルールの結合、PC 固有原本の保持、既存設定の保持を検証します。

## 旧版からの移行

`python scripts/detect-legacy.py --target <対象ディレクトリ>` で旧配置を調べます。ルート、`docs/`、`.prompts/` の直下にある Markdown の旧パス参照と、引き継ぎ内容が残る可能性のある `handoff.md` も表示します。ファイルは変更しません。履歴や例示も検出するため、該当行を確認してください。

文案を新しく作る場所は `.prompts/DRAFTS/` です。旧 `.prompts/DRAFT/` の既存ファイルを一括改名しません。`docs/reports/` と `docs/logs/` の内容を保全し、Git の除外を確認してから保存用の資料を `.reports/`、生ログを `.logs/` に移します。引き継ぎ内容を Beads の課題と永続メモリへ振り分け、移行を確認してから参照先を残します。

## ライセンス

MIT License です。詳細は [LICENSE](LICENSE) を参照してください。

## 更新履歴

各版の詳細は [リリース](https://github.com/AllegroMoltoV/my-codex-rules/releases) を参照してください。

| バージョン | 日付 | 内容 |
|---|---|---|
| v1.25.0 | 2026-12-19 | 計画作成を `project-planning` スキルに移した。反証後に要件と手順を対応付け、明らかに過剰な手順を省き、重複する手順を統合する規則を追加 |
| v1.24.0 | 2026-12-13 | Claude Code 版 v3.2.0 までの変更を反映。ファイルの配置と命名、判断の根拠、前提変更時の見直しを整理し、旧配置の検出を追加 |
| v1.23.0 | 2026-11-18 | Claude Code 版 v2.28.0 を反映。調査レポートと保存用ログ、索引を Git 追跡対象外の `.reports/` へ移し、初期設定と除外確認を更新。既存の追跡済みレポートも公開対象から外した。過去の Git 履歴は維持する |
| v1.22.0 | 2026-11-10 | Claude Code 版 v2.27.0 を反映。比較結果の文書化前に比較の組み合わせと結果をそろえ、欠けを明記する規則を追加。計画した比較の欠けを埋める検証を範囲拡大から除いた |
| v1.21.0 | 2026-11-07 | Claude Code 版 v2.26.0 の文章規則とテストの判断基準を反映。`software-test` を追加し、Windows と macOS の標準セットアップに組み込んだ |
| v1.20.0 | 2026-11-04 | Claude Code 版 v2.24.1〜v2.25.0 を反映。打ち合わせの事前確認、文章の強調表現、技術ブログの題名・抜粋・図の規則を更新 |
| v1.19.0 | 2026-10-28 | Claude Code 版 v2.22.0〜v2.24.0 を Codex 向けに反映。技術ブログ規則、依頼者の定義、一時制約と優先度の管理を更新。規約フックを両 OS のセットアップへ統合し、公式 Beads フックへ環境変数の既定値を渡す方式へ変更 |
| v1.18.0 | 2026-09-26 | 文案・一時ファイル・ログのフラット配置と `yyyymmddnn` 接頭辞を追加。作業記憶の保存先を Beads に統一し、ログ保存例も新しい命名規則へ更新 |
| v1.17.0 | 2026-09-23 | 技術ブログ専用スキルを追加し、日本語技術文書に共通する記法を既存スキルへ統合。共通ルールにはスキルの呼出し条件だけを追加。Windows と macOS のセットアップ、Windows の取り消し・復元処理、関連テストを更新 |
| v1.16.0 | 2026-09-22 | Claude Code 版 v2.19.0 の日本語出力規則を Codex 向けに反映。用言に続く「か」の疑問節を全出力から除き、成否、要否、可否、有無などの名詞へ言い換える原則を追加。「は」を主題として扱い、述語の主語との関係に応じて助詞または述語を直す検査手順も追加。共通ルール自身の該当表現、日本語技術文書スキル、回帰テストを更新 |
| v1.15.0 | 2026-09-20 | Windows と macOS の標準セットアップで、任意の `AGENTS.local.md` の追加・更新・解除を統一。共通ルールへの結合と原本保持を検証し、導入・更新手順を明記 |
| v1.14.0 | 2026-09-20 | 計画の反証を 1 回までに制限し、修正やセッション切替え後の再反証を禁止。目的達成、実行可能性、安全性、完了条件に実質的な影響がある指摘へ集中し、些末な指摘による修正や相談を増やさない規則を追加 |
| v1.13.0 | 2026-09-20 | 計画、現在地、決定事項を Beads へ集約し、確定・仮決め・未決定と確定条件を記録する運用へ変更。TDD の順序を必須とせず、境界条件や失敗経路など必要な検証を優先。関連範囲の網羅的な調査と、利用者の意向・事実認識を区別する規則を整理 |
| v1.12.0 | 2026-09-13 | `project-bootstrap` を利用者の依頼文で明示起動する手順を README と INIT へ反映。Beads のステルス初期化後に `no-git-ops` を解除し、通常のローカル Git 操作を禁止しないよう変更 |
| v1.11.0 | 2026-09-08 | Claude Code 版 v2.15.0 と v2.16.0 の規則を Codex 向けに反映。調査は承認を待たずに済ませ、計画は前提が変わる検証までに絞る。日本語技術文書スキルでは、見出しと箇条書き・表の項目名に文や疑問形を使わず、体言止めなどのラベルを使う規則を明記 |
| v1.10.0 | 2026-09-05 | Claude Code 版 v2.14.0 の判断原則を Codex 向けに反映。利用者が「かもしれない」「気がする」などの留保を付けて述べたことを実行の指示として扱わず、そのまま着手しない。確認結果または対応案を示し、未決定の判断を利用者へ返す規則を追加 |
| v1.9.0 | 2026-09-04 | Claude Code 版 v2.12.0 と v2.13.0 の行動原則を Codex 向けに反映。設計書、コード、コメント、設定など現在状態を表す成果物では、古い内容を追記で補わず置換・削除・統合する。TDD を、挙動を 1 件ずつテストして失敗を確認し、実装後に外から見える挙動を保ったまま重複の除去と命名の見直しまで行う手順として明記 |
| v1.8.0 | 2026-09-03 | macOS 向けの POSIX シェル版セットアップを追加。共通ルールとスキルをシンボリックリンクで導入し、Beads の SessionStart と記録漏れ通知フックを設定する。隔離した利用者領域を使う統合テストで、フック設定の動作と冪等性を検証 |
| v1.7.0 | 2026-09-03 | Claude Code 版 v2.11.0 の Beads 記録規則を Codex 向けに反映。課題の notes を履歴ではなく現在状態のスナップショットとして扱い、古い記述は `bd update --notes` で書き換える。残す価値のある経緯は `docs/reports` へ移し、永続メモリは `bd remember --key` で同じ記録を上書きする規則を追加 |
| v1.6.0 | 2026-08-29 | Claude Code 版 v2.10.0 の反復手順の固定化原則を Codex 向けに反映。過去の記録で再現性を確認できた手順だけを対象とし、判断が残らない部分はスクリプト、判断が残る部分は `.agents/skills` 配下のスキルへ分離する。手順本文を `AGENTS.md` や `bd remember` へ置かず、再現手順の所在だけを記録する規則を追加 |
| v1.5.0 | 2026-08-22 | Claude Code 版 v2.9.1 の計画検証規則を Codex 向けに反映。親の会話履歴を継承しないサブエージェントに計画の失敗経路を反証させ、現在のセッションより低位のモデルを使わない要件を追加 |
| v1.4.0 | 2026-08-16 | 共通ルールを Codex 向けに圧縮。日本語技術文書スキル、override 検出、Auto-review の安全な既定設定、明示起動する project-bootstrap を追加 |
| v1.3.0 | 2026-08-08 | グローバル導入とプロジェクト初期設定を分離。共通ルールをグローバルへ導入し、README と INIT を二段階運用に合わせて短縮 |
| v1.2.0 | 2026-08-08 | 移設前の `Stop` フックの置き換え、エラーと証拠なしを区別する規則を追加 |
| v1.1.0 | 2026-08-08 | Beads 公式 Codex 統合、初回セットアップスキル、記録漏れ通知、隔離検証を追加 |
| v1.0.0 | 2026-07-20 | 事実の検証、調査、報告、文書、テストなどの行動原則を追加 |
| v0.2.0 | 2026-06-06 | 計画と承認、調査記録、TDD の規則を追加 |
| v0.1.0 | 2026-03-13 | 初版 |
