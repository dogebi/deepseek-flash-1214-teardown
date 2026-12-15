# deepseek-flash-1214-teardown

AI-Native Software Engineer의 6:49 리뷰 영상 "DeepSeek Flash 12월 판: 이름은 그대로, 모델이 바뀌었다"를 챕터·자막·프레임으로 해부한 4개 언어 사이트.

- 라이브: https://dogebi.github.io/deepseek-flash-1214-teardown/ (ko) · /en/ · /zh/ · /ja/
- 원본: https://youtu.be/xDugLObvJKA

## 구성

- `scripts/build.py` — 4개 언어 index.html 생성 (`python3 scripts/build.py`)
- `scripts/make_svgs.py` + `charts.json` — 벤치마크 SVG 차트 3종 × 4개 언어
- `scripts/make_transcript.py` — VTT → `transcript.js`
- `styles.css`(FileOS 다크/라이트) · `theme.js` — 테마 토글
- `assets/frames/` 영상 프레임 · `assets/svg/<lang>/` 차트

## 갱신

```
python3 scripts/make_svgs.py --spec charts.json --out assets/svg
python3 scripts/build.py
git add -A && git commit -m "..." && git push origin main
```
