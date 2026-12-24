<p align="center">
  <img src="portfolio-banner.svg" width="100%" alt="KwangAn Lee — Data Science, Machine Learning and LLM" />
</p>

안녕하세요. 공간 데이터와 스포츠 영상, 한국어 텍스트를 분석하는 **KwangAn Lee**입니다.

저는 **모델이 놓친 사례에서 다음 실험의 단서를 찾습니다.** 보행자 안전 연구에서는 정확도가 높아도 놓칠 수 있는 지역을 살폈고, 자기소개서 추천 엔진에서는 언어 모델이 미래 계획을 이미 해낸 일로 오해하는 이유를 추적했습니다.

[대표 프로젝트](#selected-projects) · [실험 기록](#project-notes) · [발표·수상·대회](#experience) · [기술과 실습](#technical-skills)

## Selected Projects

### [DG2CAM · 보행자 안전 점검의 우선순위](https://github.com/FreeRease/dg2cam-pedestrian-hotspots)

전국 도로 격자 156,902개를 전부 미등재로 분류해도 정확도는 99.75%입니다. 그렇게 하면 정작 찾아야 할 **사고다발지역 등재 격자 395개를 모두 놓칩니다.**

팀에서 모델링과 검증을 맡아 점검 대상을 상위 5%로 좁혔을 때 등재 격자를 얼마나 찾는지 비교했습니다. 학습에 쓰지 않은 행정동을 바꿔 가며 5회 평가한 결과, XGBoost는 등재 격자의 <strong>평균 89.4%</strong>를 포착했습니다. 이후 팀은 전국 자료로 다시 학습한 모델을 이용해 미등재 격자 1,332개를 추가 점검 후보로 제안했습니다.

[네 모델의 성능 비교](https://github.com/FreeRease/dg2cam-pedestrian-hotspots/blob/main/model-comparison.csv) · [전국 점검 지도와 보고서](https://github.com/FreeRease/dg2cam-pedestrian-hotspots/blob/main/docs/dg2cam-final-report.pdf) · [우수논문상 공동 수상 기록](https://sites.google.com/view/knusserz/research-time-line-photo/%EC%97%B0%EA%B5%AC%EC%99%80-%ED%95%99%EC%88%A0-2026-%ED%95%98%EB%B0%98%EA%B8%B0-12knu#h.19f15e3eb48800cf_84)

### [남자 도마 영상 분석 · 손을 짚고 뗀 순간 찾기](https://github.com/FreeRease/gymnastics-vault-analysis)

도마를 짚은 장면을 한 프레임만 찾아도 손 지지 시간을 잴 수 있을까요?

팀에서 영상 전처리와 자세 특징 추출, 모델링과 평가를 맡았습니다. 남자 도마 8시도에 여자 도마 21시도를 더해 학습하자, 남자 도마 64시도 중 AI 보조 판독 구간과 한 프레임이라도 겹친 경우가 **4회에서 23회**로 늘었습니다. 손이 닿고 떨어진 시점이 모두 판독 범위에 든 경우는 **0회에서 10회**로 늘었습니다.

그래서 점수 예측 실험에는 영상에서 따로 판독한 동작 시간을 썼습니다. 공식 수행 점수와 착지 자세가 있는 19시도에서 몸통 기울기에 손 지지 시간과 제2비행 시간을 더하자 평균절대오차가 **0.242점에서 0.266점으로 커졌습니다.** 학습 자료의 평균 점수를 그대로 썼을 때의 오차는 0.239점이었습니다.

[손 지지 판정 그림](https://github.com/FreeRease/gymnastics-vault-analysis/blob/main/figures/timeline.svg) · [움직임 특징과 단계 판정 코드](https://github.com/FreeRease/gymnastics-vault-analysis/blob/main/src/motion.py) · [점수 예측과 자세 추정기 비교](https://github.com/FreeRease/gymnastics-vault-analysis/blob/main/docs/experiments.md)

### [EPICK · 자기소개서에 쓸 경험을 추천하는 LLM](https://github.com/FreeRease/epick-w4-portfolio)

앞으로 배우겠다는 계획을 이미 해낸 일로 추천해도 될까요? 가상 사례 6개를 비교했을 때 **네 모델이 모두 같은 계획을 실제 학습 경험으로 잘못 판단**했습니다.

저는 경험 추천 엔진을 맡아 모델이 인용한 문장에서 **누가, 무엇을, 실제로 했는지** 검사하는 코드를 만들었습니다. 근거가 부족하면 판단을 보류하고 확인 질문을 돌려줍니다. 코드가 잡아낸 오류를 따로 기록해 모델 자체의 판단과 최종 추천을 구분했습니다.

[원문을 대조하는 코드](https://github.com/Team-1AM-Club/Project_EPICK_Engine/blob/9121219e06c83a29251ee60c6c48849bd902c4c7/epick_w4/detailed_recommendation.py#L100-L133) · [모델별 오류 비교](https://github.com/Team-1AM-Club/Project_EPICK_Engine/blob/9121219e06c83a29251ee60c6c48849bd902c4c7/docs/w4-staged-result-2026-09-18.md#L19-L42) · [Windows·Linux에서 각각 통과한 테스트 497개](https://github.com/FreeRease/epick-w4-portfolio/blob/main/verification-summary.json)

### [한국어 뉴스 제목 분류 · KLUE YNAT](https://github.com/FreeRease/korean-news-classification)

사회 기사를 생활문화로 잘못 분류한 건수가 916건에서 218건으로 줄었습니다. 그렇다면 **698건을 바로잡은 걸까요?**

저는 일곱 분야의 뉴스를 분류하는 팀에서 모델 구현과 오류 분석을 맡았습니다. LSTM의 미등록 단어 처리와 학습률을 바꾼 여섯 실험 모두 기준 점수를 넘지 못했습니다. 그래서 단어 안의 글자 조합도 활용하는 TF-IDF와 LinearSVC를 시험했습니다.

처음에 틀린 916건을 하나씩 대조하니 **624건을 바로잡았습니다.** 153건은 생활문화에 남았고, 139건은 다른 오답으로 바뀌었습니다. 반대로 새로 생활문화로 잘못 분류한 사회 기사도 65건이었습니다.

공식 검증 자료(Dev) 9,107건에서 Macro-F1은 **0.5944에서 0.7964**로 올랐습니다. 이 자료의 오류를 보고 다음 실험을 설계했으므로 새 기사에서의 개선 폭은 별도로 확인해야 합니다.

[오답의 이동 경로](https://github.com/FreeRease/korean-news-classification/blob/main/figures/error-flow.svg) · [후보 선택 코드](https://github.com/FreeRease/korean-news-classification/blob/main/src/ynat_model.py) · [내부 검증과 공식 Dev 비교](https://github.com/FreeRease/korean-news-classification/blob/main/docs/experiments.md)

### [집:착 · 서울의 주거환경 비교](https://github.com/FreeRease/zipchak-data-modeling)

집을 고를 때는 한 주소가 궁금하지만 침수 이력은 자치구별로, 병원은 시설별로, 소음은 측정소별로 기록됩니다. 저는 전처리와 지표 설계를 맡아 **침수·치안·의료 접근성·생활 혼잡도·소음**을 비교할 수 있도록 주소와 시간 단위를 맞췄습니다.

소음은 측정소 9곳의 자료로 서울 전역 1만 개 격자의 값을 추정했습니다. 지도를 세밀하게 그려도 관측 지점 수는 그대로입니다. 그래서 지표마다 어디까지 측정했고 어디부터 추정했는지를 정리했습니다.

[소음의 측정값과 추정값](https://github.com/FreeRease/zipchak-data-modeling/blob/main/feature-metadata.json#L236-L335) · [전처리 함수 목록](https://github.com/FreeRease/zipchak-data-modeling/blob/main/notebook-index.json)

## Project Notes

| 실험 질문 | 결과를 읽는 법 | 수치 검증 |
|:---|:---|:---|
| 손 지지 구간 검출과 점수 예측을 왜 따로 검증했을까? | [판정 기준과 오차 비교](https://github.com/FreeRease/FreeRease/tree/main/projects/vault) | [검출 건수와 점수 오차 계산](https://github.com/FreeRease/gymnastics-vault-analysis/blob/main/verify.py) |
| 뉴스 분류의 오답이 줄어든 수와 실제로 고친 수는 왜 다를까? | [사회 기사 916건의 행방](https://github.com/FreeRease/FreeRease/tree/main/projects/ynat) | [분야별 F1과 정답 변화 계산](https://github.com/FreeRease/korean-news-classification/blob/main/verify.py) |

## Experience

- **2026.11.13 · 융복합지식학회 추계학술대회** — 보행자 안전 연구를 구두로 발표하고 대학생논문경진대회에서 팀과 함께 [우수논문상](https://sites.google.com/view/knusserz/research-time-line-photo/%EC%97%B0%EA%B5%AC%EC%99%80-%ED%95%99%EC%88%A0-2026-%ED%95%98%EB%B0%98%EA%B8%B0-12knu#h.19f15e3eb48800cf_84)을 받았습니다.
- **2026.10.27 · D-G2CAM 2026** — 미등재 도로 격자의 점검 우선순위를 [연구 포스터](https://github.com/FreeRease/dg2cam-pedestrian-hotspots/blob/main/docs/dg2cam-research-poster.pdf)로 발표했습니다. [공식 프로그램](https://www.d-g2cam.com/program_2026.asp)
- **2023 · [제주 특산물 가격 예측 AI 경진대회](https://dacon.io/competitions/official/236176/overview/description)** — 감귤과 양배추 등 다섯 품목의 가격을 예측하는 시계열 회귀 과제에 개인으로 참가했습니다. [DACON 성적표](https://dacon.io/myprofile/421398/competition)에 표시된 순위는 **68위 / 1,093**으로, 상위 약 6.2%에 해당합니다. [평가 기준 RMSE](https://dacon.io/competitions/official/236176/overview/rules)
- **2023.07.01–09.18 · [LG Aimers / Data Intelligence 3기](https://www.lgaimers.ai/)** — [온라인 채널 제품 판매량 예측 해커톤](https://dacon.io/competitions/official/236129/overview/description)에 참여했습니다.

## Technical Skills

- **공간 데이터 분석** — Python, pandas, NumPy, GeoPandas로 좌표와 행정구역을 연결하고, 측정소 사이의 값을 추정했습니다.
- **영상과 텍스트 분석** — OpenCV로 프레임 사이의 움직임과 윤곽을 추출했습니다. 한국어 뉴스 분류에서는 LSTM과 문자·단어 TF-IDF를 비교하고 오답이 어떻게 바뀌었는지 추적했습니다.
- **모델링과 검증** — scikit-learn, XGBoost, LightGBM으로 모델을 비교했습니다. 보행자 연구에서는 행정동별로, 도마 점수 예측에서는 선수와 대회별로 학습·평가 자료를 나눴습니다.
- **LLM 응용과 연동** — FastAPI와 SQLite를 사용해 추천 결과를 전달하고, 중복 요청과 철회 처리를 테스트했습니다. GitHub Actions에서 두 운영체제의 결과를 확인했습니다.

**초기 실습 기록** · [R로 엑셀 자료 결합하기](https://github.com/FreeRease/R) · [HD현대 AI Challenge 선박 대기시간 예측 실습](https://github.com/FreeRease/-HD-AI)
