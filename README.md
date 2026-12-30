# ✅ todo-cli

**Pythonの標準ライブラリだけで動く、軽量・高速なToDo管理CLI。**
インストール不要。`todo.py` 1ファイルをコピーすれば、今すぐ使えます。

## ✨ 特長

- 🪶 **依存ゼロ** — Python 3 の標準ライブラリのみ
- 📝 **Markdown出力** — チェックリスト形式でそのままメモやIssueに貼れる
- 🔍 **絞り込み表示** — 完了 / 未完了だけをサッと確認
- 💾 **シンプルな保存形式** — データは人間が読める `todo.json` に保存

## 🚀 クイックスタート

```
python todo.py add "牛乳を買う"
python todo.py add "READMEを書く"
python todo.py done 1
python todo.py list
```

```
1. [x] 牛乳を買う
2. [ ] READMEを書く
```

## 📖 コマンド一覧

| コマンド | 説明 |
| --- | --- |
| `add "テキスト"` | タスクを追加 |
| `list` | 一覧表示 |
| `list --done` | 完了済みのみ表示 |
| `list --todo` | 未完了のみ表示 |
| `list --md` | Markdownのチェックリスト形式で表示 |
| `done 番号` | タスクを完了にする |

`--done` / `--todo` は同時に指定できません。`--md` とは組み合わせ可能です。
絞り込んでも番号は元のままなので、表示された番号をそのまま `done` に使えます。

### Markdown出力の例

```
$ python todo.py list --md
- [x] 牛乳を買う
- [ ] READMEを書く
```

## 🗂 データ

タスクはカレントディレクトリの `todo.json` に保存されます。

```json
[
  { "text": "牛乳を買う", "done": true },
  { "text": "READMEを書く", "done": false }
]
```
