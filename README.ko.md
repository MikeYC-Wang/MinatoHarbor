# MinatoHarbor · 港町建設記録

> **Every contribution builds a harbor.**

[繁體中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./profile-hud-dark.svg">
  <img width="100%" src="./profile-hud-light.svg" alt="대만 지룽항과 GitHub 활동 기록">
</picture></a>
</div>

부드러운 스크롤을 위해 기본 이미지는 정적입니다. 애니메이션 보기: [아침](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg) · [야간](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg)

MinatoHarbor는 지난 1년의 GitHub 활동을 대만 지룽항의 모습으로 그립니다. 하루가 한 필지에 해당합니다. 나침반은 축별로 정규화한 도형과 실제 수치를 함께 표시합니다. 언어 비율은 기본적으로 포크와 보관된 저장소를 제외한 공개 저장소의 바이트 수로 계산합니다. 연속 기여 기록은 지난 1년 기준입니다.

## 생성 및 설정

Python 3.11 이상을 사용하세요. 공개 정보를 읽을 수 있는 토큰을 환경 변수 `GH_PAT` 또는 `GITHUB_TOKEN`에 설정합니다. 계정은 `HUD_USERNAME`으로 변경할 수 있습니다.

```sh
python -m pip install -r src/requirements.txt
python -m unittest discover -s tests
python src/generate_hud.py
```

포크한 뒤 Actions에서 **MinatoHarbor Updater**를 활성화하고 처음에는 수동 실행하세요. 이후 매일 UTC 16:00에 갱신합니다. 기본 계정은 저장소 소유자이며 Actions 변수 `HUD_USERNAME`으로 변경할 수 있습니다. 저장에는 `contents: write`가 필요합니다. 필요하면 API 읽기용 `GH_PAT`를 Secrets에 등록하세요.

[기본 설정](src/config.py) · [아침 테마](src/light.json) · [야간 테마](src/dark.json) · [모바일 지원 삽입 예시](README.md#github-profile-引用)

`ANIMATED = False`로 애니메이션을 끌 수 있습니다. 기존 `profile-hud.svg`는 데스크톱 야간 버전입니다. 직접 그린 SVG를 사용합니다. [MIT](LICENSE)
