# WebWatcher  
**Webページの変更を自動検知し、Slackへ即時通知する業務向け監視ツール**

> 手動で行っていた  
> 「Webページを定期的に確認する作業」を  
> **完全に自動化**することを目的に開発しました。

---

## 📌 概要
本ツールは以下のような **業務課題を持つ方**を想定しています。

- Webサイトの更新確認を人手で行っている
- 更新されたかどうかだけを知りたい
- 毎日・毎週の確認作業を自動化したい
- Slackなど既存ツールで通知を受け取りたい

---

## ✨ 主な機能
- Webページの HTML 取得
- CSSセレクタ / JSONキーによる値抽出
- 前回スナップショットとの差分判定
- 変更検知時のみ Slack へ通知
- Swagger UI による操作・確認

---

## 🛠 技術スタック
| 分類 | 技術 |
|---|---|
| 言語 | Python 3 |
| Webフレームワーク | FastAPI |
| HTTPクライアント | requests / httpx |
| HTML解析 | BeautifulSoup |
| DB | SQLite |
| ORM | SQLAlchemy |
| 通知 | Slack Incoming Webhook |
| API確認 | Swagger UI |

※ いずれも Python の標準的なライブラリ・構成を採用しており、  
保守・拡張がしやすい設計です。

---

## 🧩 システム構成（処理フロー）
[Swagger / API]
↓
[FastAPI]
↓
[HTML取得]
↓
[抽出ロジック]
↓
[前回データと比較]
↓
changed = true ?
↓
[Slack通知]

---

## 🚀 セットアップ手順

### 1️⃣ リポジトリをクローン
```bash
git clone https://github.com/yourname/webwatcher.git
cd webwatcher
```

### 2️⃣ 仮想環境を作成・有効化
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3️⃣ 依存関係をインストール
```bash
pip install -r requirements.txt
```

### 4️⃣ 環境変数を設定（Slack通知）
プロジェクト直下に .env ファイルを作成し、以下を記載します。
```env
NOTIFY_WEBHOOK_URL=YOUR_SLACK_WEBHOOK_URL
```

---

## ▶️ 起動方法
以下のコマンドで FastAPI サーバーを起動します。

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

起動後、ブラウザで以下にアクセスします。
http://127.0.0.1:8000/docs
Swagger UI が表示され、API の操作・確認ができます。

---

## 🧪 動作確認（変更検知 → Slack通知）

### ① 監視対象を登録

Swagger UI から POST /targets を実行します。

```json
{
  "name": "Example.com Monitor",
  "url": "https://example.com",
  "enabled": true,
  "interval_seconds": 3600,
  "selector": "h1",
  "extract_type": "text",
  "timeout_seconds": 10
}
```

### ② 初回実行（基準値を保存）
POST /targets/{id}/run を実行します。

```json
{
  "changed": false
}
```

※ 初回は比較対象がないため、変更なしとなります。

### ③ selector を変更して差分を作る

PATCH /targets/{id} を実行し、取得対象を変更します。

```json
{
  "selector": "p"
}
```

### ④ 再実行（変更検知）

再度 POST /targets/{id}/run を実行します。

```json
{
  "changed": true
}
```

※ 実運用では定期実行（cron等）と組み合わせることで  
完全自動の監視が可能です。

---

## 📣 Slack通知例

```
🚨 WebWatcher 変更を検知しました
- target_id: 1
- url: https://example.com/
- value: This domain is for use in documentation examples...
- diff: Value changed
```

---

## 🧠 工夫した点（実務を意識した設計）
- 変更があった場合のみ通知するため、通知ノイズを防止
- エラー発生時もシステム全体が停止しないよう例外処理を実装
- HTML / JSON 両対応で、さまざまなサイトに対応可能
- 機能ごとに責務を分離し、将来的な拡張・修正が容易

---

## 🔮 今後の拡張予定
• 定期実行（cron / BackgroundTasks）
• 変更前・変更後の差分内容の可視化
• 複数通知先対応（Slack / Email）
• 管理画面UIの追加

---

## 👤 作者
- Python を用いた業務自動化・Webスクレイピングを中心に個人開発
- 手作業で行われている業務を、どう自動化できるかを重視
- 小規模ツールから継続運用を前提とした仕組みまで対応可能

---

## 📄 ライセンス

MIT License

---

## 📩 お仕事について
Web監視・スクレイピング・業務自動化に関する  
ご相談・カスタマイズ対応が可能です。
