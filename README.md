# Task Discord Bot

## 📝 概要 (Overview)

**Task Discord Bot** は、**Discord**と**タスク管理**をシームレスに連携させるためのBotです。

Asanaのようなタスク管理の利便性と、Discord Ticket Toolの手軽さを組み合わせることを目的としています。
各タスクに対して専用のDiscordスレッドを自動で作成・紐付けし、議論の場を集約。タスクの状況は特定のチャンネルで一覧でき、チームのタスク可視性を高めます。

インフラストラクチャとして**AWS (Amazon Web Services)** を利用し、コンテナベースの安定した環境で常時稼働します。Discord Gateway APIとの WebSocket 長時間接続を維持するため、AWS Fargate を採用しています。

## ✨ 主な機能 (Features)

  * **タスク一覧の常時表示:** 指定したチャンネルにタスクの一覧を埋め込みメッセージとして表示し、タスクの追加や更新があるたびに自動で内容を更新します。
  * **タスクとスレッドの自動連携:** `/add`コマンドでタスクを追加すると、そのタスク専用のスレッドが自動的に作成され、議論を集約できます。
  * **Amazon DynamoDB連携:** 作成されたタスクはすべてAmazon DynamoDBに保存されるため、高速なデータアクセスとスケーラビリティを実現します。
  * **シンプルなスラッシュコマンド:** `/setup`, `/add`, `/update`, `/delete` といった直感的なコマンドで、誰でも簡単にタスクを操作できます。

## 🤖 使い方 (Usage)

### サーバーへの導入方法

1.  このBotをサーバーに招待します。
2.  タスク一覧を表示させたいチャンネルで、`/setup`コマンドを実行します。

### コマンド一覧

| コマンド | 説明 |
| :--- | :--- |
| `/setup` | タスク一覧を表示する埋め込みメッセージをチャンネルにセットアップします。 |
| `/add <title> [assignee]` | 新しいタスクを追加します。同時にタスク用のスレッドが作成されます。`assignee`は任意で担当者をメンションできます。 |
| `/update <task_id> <status>` | 指定したタスクIDのステータス（例: `Open`, `In Progress`, `Done`）を更新します。 |
| `/delete <task_id>` | 指定したタスクIDのタスクを削除し、関連するスレッドを自動でアーカイブ（クローズ）します。 |

-----

## 🛠️ 開発者向け情報 (For Developers)

このBotはコンテナとしてビルドされ、AWS Fargate上で常時稼働します。Discord Gateway API との WebSocket 長時間接続を維持するため、Lambda ではなく Fargate を選択しています。インフラのプロビジョニングにはTerraformを使用し、GitHub Actionsを通じてCI/CDパイプラインが構築されています。

### 🏗️ アーキテクチャの特徴

- **常時稼働**: Discord からのイベントを24/7で受信するため、Fargate で常時稼働
- **WebSocket接続**: Discord Gateway API との長時間接続を維持
- **高可用性**: ECS サービスによる自動復旧とヘルスチェック
- **スケーラビリティ**: 必要に応じてタスク数を自動調整可能

### 🚀 使用技術

  * **実行環境:** AWS Fargate (on Amazon ECS) ※WebSocket長時間接続のため
  * **言語:** Python
  * **データベース:** Amazon DynamoDB ※高速読み書き、サーバーレス
  * **キャッシュ:** Amazon ElastiCache (Redis) ※セッション管理、高速アクセス
  * **コンテナ:** Docker
  * **IaC:** Terraform
  * **パッケージ管理:** uv
  * **Linter & Formatter:** Ruff
  * **型チェッカー:** ty
  * **CI/CD:** GitHub Actions

### 🏗️ 環境構築手順

1.  **リポジトリのクローン:**

    ```bash
    git clone https://github.com/your-username/your-repository.git
    cd your-repository
    ```

2.  **必要なツールのインストール:**
    *   [uv](https://github.com/astral-sh/uv) (pip install uv)
    *   [Docker](https://docs.docker.com/get-docker/)
    *   [Terraform](https://learn.hashicorp.com/tutorials/terraform/install-cli)
    *   [AWS CLI](https://aws.amazon.com/jp/cli/)

3.  **Python仮想環境の作成と有効化:**

    ```bash
    uv venv
    source .venv/bin/activate
    ```

4.  **依存関係のインストール:**

    ```bash
    uv pip install -r requirements.txt
    ```

5.  **AWS認証情報の設定:**

    *   AWSアクセスキー、シークレットキー、リージョンを設定します。([AWS CLIの設定方法](https://docs.aws.amazon.com/ja_jp/cli/latest/userguide/cli-configure-quickstart.html)を参照)

6.  **Terraformの環境変数の設定:**

    *   `terraform/` ディレクトリに `terraform.tfvars` ファイルを作成し、環境固有の変数を定義します。
    *   Discord Botのトークンなどの秘匿情報は、AWS Systems Manager Parameter StoreやAWS Secrets Managerに保存し、Terraformからデータソースとして参照することを推奨します。

    **terraform.tfvars の設定例:**
    ```hcl
    region = "ap-northeast-1"

    // 例: SSMパラメータストアから読み込む場合
    // discord_bot_token_ssm_path = "/discord-bot/token"
    // discord_public_key_ssm_path = "/discord-bot/public-key"
    ```

### 開発フロー

1.  ローカル環境でPythonコード (`src/`配下) を編集します。
2.  ローカルでコードのチェックを実行します。
    ```bash
    # フォーマット
    uv ruff format .
    # Lintチェック
    uv ruff check .
    # 型チェック
    uv ty check
    ```
3.  ローカルでDockerイメージをビルドし、動作確認を行います。
    ```bash
    docker build -t task-discord-bot .
    docker run --env-file .env task-discord-bot
    ```
4.  Terraformでインフラの変更を計画・適用します。
    ```bash
    cd terraform
    terraform init
    terraform plan
    terraform apply
    ```
    ※ `terraform apply` を実行すると、ECRへのイメージプッシュとFargateサービスの更新が行われるように設定します。

### CI/CD (自動デプロイ)

このリポジトリでは、`main` ブランチへのプッシュやプルリクエスト時に、GitHub Actionsによって以下のCI/CDパイプラインが自動的に実行されます。

**CI (継続的インテグレーション):**
1.  **Lint & Formatチェック:** `Ruff` を使用してコードスタイルをチェックします。
2.  **型チェック:** `ty` を使用して静的な型チェックを実行します。
3.  **(オプション) テスト:** `pytest` などでユニットテストを実行します。
4.  **インフラ差分チェック:** プルリクエスト作成時に `terraform plan` を実行し、インフラの変更差分をPRコメントに自動で表示します。

**CD (継続的デプロイ):**
`main`ブランチへのマージ後、以下のデプロイプロセスが実行されます。
1.  Dockerイメージをビルドし、Amazon ECR (Elastic Container Registry) にプッシュします。
2.  `terraform apply` を実行し、インフラの変更を適用します（新しいDockerイメージでFargateサービスを更新するなど）。

#### インフラ差分の自動コメント機能

プルリクエスト作成時に、Terraformの `terraform plan` コマンドの結果が自動的にPRにコメントされます。これにより、マージ前にインフラの変更内容を確認できます。

**コメント例:**
```
## Terraform Plan 📋

Plan: 2 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  + ecs_service_name = "discord-bot-service"

Terraform will perform the following actions:

  # aws_ecs_service.discord_bot will be created
  + resource "aws_ecs_service" "discord_bot" {
      + cluster         = "discord-bot-cluster"
      + desired_count   = 1
      + name            = "discord-bot-service"
      + task_definition = (known after apply)
    }

  ~ aws_ecs_task_definition.discord_bot will be updated in-place
  ~ resource "aws_ecs_task_definition" "discord_bot" {
      ~ container_definitions = jsonencode(
          ~ [
              ~ {
                  ~ image = "123456789.dkr.ecr.ap-northeast-1.amazonaws.com/discord-bot:v1.0" -> "123456789.dkr.ecr.ap-northeast-1.amazonaws.com/discord-bot:v1.1"
                }
            ]
        )
    }
```

この機能により、レビュアーはコードの変更だけでなく、インフラへの影響も事前に把握できるため、より安全なデプロイが可能になります。

### ディレクトリ構成
├── .github/
│   └── workflows/
│       └── deploy.yml          # GitHub ActionsによるCI/CD設定
├── src/
│   ├── app.py                  # アプリケーションのエントリーポイント
│   ├── handlers/               # コマンドごとの処理ロジック
│   └── services/               # 外部サービス連携や共通処理
├── terraform/
│   ├── main.tf                 # メインのTerraform定義ファイル
│   ├── variables.tf            # 変数定義
│   └── outputs.tf              # 出力定義
├── tests/
│   └── ...
├── .gitignore
├── Dockerfile                  # コンテナイメージをビルドするための定義
├── pyproject.toml              # Ruff, ty, uv の設定ファイル
├── requirements.txt            # Pythonの依存パッケージリスト
└── ...
