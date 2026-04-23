# Claude Code バグ修正チュートリアル

Claude Code を使ってバグのあるPythonスクリプトを修正する体験ができるリポジトリです。

---

## このチュートリアルでできること

- バグのあるコードを Claude Code に渡して、自動で発見・修正してもらう
- Claude Code の基本的な使い方を体験する

---

## 前提条件

- Python 3 がインストールされていること
- Claude Code がインストールされていること（[インストール方法](https://docs.anthropic.com/ja/docs/claude-code/getting-started)）

---

## 手順

### Step 1: リポジトリをクローンする

```bash
git clone https://github.com/makaloni6/fix_tutorial.git
cd fix_tutorial
```

### Step 2: スクリプトを実行してバグを確認する

```bash
python3 grade_calculator.py
```

以下のようなエラーが表示されます。

```
=== 成績計算機 ===
科目: ['数学', '英語', '理科', '社会', '国語']
スコア: [85, 92, '78', 88, 95]
Traceback (most recent call last):
  File "grade_calculator.py", line 54, in <module>
    main()
  File "grade_calculator.py", line 41, in main
    average = calculate_average(scores)
  File "grade_calculator.py", line 7, in calculate_average
    total += score
TypeError: unsupported operand type(s) for +=: 'int' and 'str'
```

エラーの意味がわからなくても大丈夫です。Claude Code に任せましょう。

### Step 3: Claude Code を起動する

```bash
claude
```

### Step 4: Claude Code にバグ修正を依頼する

Claude Code のプロンプトに以下のように入力してください。

```
このコードを実行したらエラーが出ました。バグを全部見つけて修正してください。
```

Claude Code がコードを読み込み、エラーの原因を特定して修正します。

### Step 5: 修正後のスクリプトを実行して確認する

```bash
python3 grade_calculator.py
```

以下の出力が表示されれば成功です。

```
=== 成績計算機 ===
科目: ['数学', '英語', '理科', '社会', '国語']
スコア: [85, 92, 78, 88, 95]
平均点: 87.6
成績: B
コメント: よくできました
最高点: 95
最低点: 78
```

---

## バグの内容（ネタバレ注意）

<details>
<summary>クリックして確認する</summary>

**Bug 1: スコアリストに文字列が混入（TypeError）**
`scores` リストの `78` が文字列 `"78"` になっているため、整数との足し算でクラッシュします。

**Bug 2: 平均の計算式が誤っている（論理バグ）**
`len(scores)` ではなく `len(scores) + 1` で割っているため、平均が低く計算されます。

**Bug 3: 成績判定の条件順序が逆（論理バグ）**
`>= 60` の条件が最初に来るため、どんな点数でも `"D"` と判定されてしまいます。

**Bug 4: 辞書のキー大文字小文字の不一致（KeyError）**
コメント辞書のキーは大文字（`"A"`, `"B"` など）なのに、`grade.lower()` で小文字に変換してから参照しているため `KeyError` が発生します。

</details>
