# FastAPI Docker アプリケーション

シンプルなFastAPIアプリケーションをDockerで実行するプロジェクトです。

## 🐳 Dockerを使うメリット

### ✨ 環境の統一
- **どのマシンでも同じ環境**：Windows、Mac、Linuxどれでも同じように動作
- **バージョン管理の悩み解消**：Pythonのバージョンやライブラリの違いで動かないということがない
- **新メンバーでもすぐ開発開始**：`docker compose up`一つで開発環境が完成

### 🚀 開発効率の向上
- **環境構築時間ゼロ**：複雑なセットアップ不要、コマンド一つで起動
- **クリーンな環境**：ローカル環境を汚さない、プロジェクトごとに独立
- **簡単リセット**：問題が起きてもコンテナを削除すれば元通り

### 🔒 本番環境との一致
- **デプロイ時のトラブル激減**：開発環境と本番環境が同じ構成
- **「うちのマシンでは動くのに...」問題の解決**：どこでも同じコンテナが動作
- **スケーラビリティ**：必要に応じて簡単にコンテナを複数起動可能

## 📋 概要

このプロジェクトは、FastAPIを使用したWeb APIをDockerコンテナ内で動作させる最小構成のサンプルです。初心者にもわかりやすく、Dockerを使ったPython Web開発の基礎を学ぶことができます。

## 🏗️ プロジェクト構成

```
docker/
├── app/
│   └── main.py          # FastAPIアプリケーションのメインファイル
├── docker-compose.yml   # Dockerコンテナの設定ファイル
├── Dockerfile          # Dockerイメージの作成手順
├── requirements.txt    # Pythonライブラリの依存関係
└── README.md          # このファイル
```

## 🚀 使い方

### 1. 必要な環境

- Docker
- Docker Compose

### 2. アプリケーションの起動

```bash
# プロジェクトディレクトリに移動
cd docker

# コンテナをビルドして起動
docker compose up --build
```

### 3. 動作確認

ブラウザで以下のURLにアクセス：

- **メインページ**: http://localhost:8080
- **APIドキュメント**: http://localhost:8080/docs
- **項目取得API**: http://localhost:8080/items/1?q=test

## 📚 API エンドポイント

### 🏠 ルートエンドポイント
- **URL**: `GET /`
- **説明**: 簡単な挨拶メッセージを返します
- **レスポンス**: `{"Hello": "World"}`

### 📦 アイテム取得エンドポイント
- **URL**: `GET /items/{item_id}`
- **説明**: 指定されたIDのアイテム情報を返します
- **パラメータ**:
  - `item_id` (必須): アイテムのID番号
  - `q` (オプション): 追加の検索クエリ
- **例**: `/items/5?q=hello`
- **レスポンス**: `{"item_id": 5, "q": "hello"}`

## 🛠️ 開発用コマンド

### コンテナの操作
```bash
# バックグラウンドで起動
docker compose up -d --build

# ログの確認
docker compose logs -f api

# コンテナの停止
docker compose down

# コンテナを削除して完全にクリーンアップ
docker compose down --volumes --rmi all
```

### ローカル開発（Dockerなし）
```bash
# 依存関係のインストール
pip install -r requirements.txt

# アプリケーションの直接実行
uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

## 🔧 技術詳細

### 使用技術
- **FastAPI**: 高速で現代的なPython Web フレームワーク
- **Uvicorn**: ASGI サーバー（FastAPI用）
- **Docker**: アプリケーションのコンテナ化
- **Docker Compose**: 複数コンテナの管理

### Dockerの仕組み

1. **Dockerfile**: 
   - Python 3.9の軽量イメージをベースに使用
   - 必要なライブラリをインストール
   - アプリケーションコードをコピー
   - Uvicornサーバーで起動

2. **docker-compose.yml**:
   - ポート8080でアクセス可能に設定
   - ローカルの`app`フォルダをコンテナ内にマウント
   - コードを変更すると自動的に反映される（ホットリロード）

## 🎯 学習ポイント

### 初心者向け
- FastAPIの基本的な使い方
- Dockerを使ったPythonアプリケーションの実行
- REST APIの基本概念

### 中級者向け
- コンテナ化の利点と実装方法
- 開発環境と本番環境の分離
- API設計のベストプラクティス

## 🔍 トラブルシューティング

### よくある問題

**ポートが使用中のエラー**
```bash
# ポート8080を使用しているプロセスを確認
lsof -i :8080

# 別のポートを使用する場合（docker-compose.ymlを編集）
ports:
  - "8081:8080"  # ローカルポート8081に変更
```

**コンテナがビルドできない**
```bash
# Dockerイメージとコンテナを完全に削除
docker system prune -a

# 再度ビルド
docker compose up --build --force-recreate
```

## 📝 次のステップ

このサンプルを理解したら、以下に挑戦してみてください：

1. **データベース連携**: PostgreSQLやMongoDBとの接続
2. **認証機能**: JWT トークンを使った認証システム
3. **テスト**: pytestを使った自動テスト
4. **本番デプロイ**: AWS、GCP、Herokuへのデプロイ

## 📞 サポート

質問や問題がある場合は、プロジェクトのIssueまたはDiscussionでお気軽にお聞きください。

---

**Happy Coding! 🎉**