# MinatoHarbor · 港町建設記録

> **Every contribution builds a harbor.**

[繁體中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile-hud-dark.svg">
  <img width="100%" src="./profile-hud-light.svg" alt="基隆の港町と GitHub の活動記録">
</picture></a>
</div>

スクロール時の負荷を抑えるため、埋め込み画像は静止画です。アニメーションはこちら：[朝の港](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg) · [夜の港](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg)

MinatoHarbor は過去 1 年の GitHub の活動を、台湾の基隆港をイメージした海図に描きます。1 日が 1 区画に対応します。羅針盤には軸ごとに正規化した図形と実数を併記。言語の割合は、既定でフォークとアーカイブを除く公開リポジトリのバイト数から計算します。連続記録は過去 1 年分です。

## 生成と設定

Python 3.11 以上で、公開情報を読み取れるトークンを環境変数 `GH_PAT` または `GITHUB_TOKEN` に設定します。対象ユーザーは `HUD_USERNAME` で変更できます。

```sh
python -m pip install -r src/requirements.txt
python -m unittest discover -s tests
python src/generate_hud.py
```

フォーク後は Actions の **MinatoHarbor Updater** を有効にし、初回は手動実行してください。毎日 UTC 16:00 に更新されます。対象は所有者または Actions 変数 `HUD_USERNAME` です。書き込みには `contents: write` が必要です。必要に応じて API 読み取り用の `GH_PAT` を Secrets に登録してください。

[基本設定](src/config.py) · [朝の港](src/light.json) · [夜の港](src/dark.json) · [スマートフォン対応の埋め込み例](README.md#github-profile-引用)

`ANIMATED = False` でアニメーションを停止できます。従来の `profile-hud.svg` は夜の横長版です。オリジナルの SVG イラストを使用しています。[MIT](LICENSE)
