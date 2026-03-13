# gemini-ocr

Google Cloud Vision API를 사용한 한국어 OCR 도구

## 사전 준비

### 1. gcloud CLI 설치

```bash
brew install google-cloud-sdk
```

### 2. Google 계정으로 로그인 및 인증 설정

프로젝트 ID를 지정하여 로그인하면 ADC(Application Default Credentials)와 quota project가 한 번에 설정됩니다.

```bash
gcloud auth application-default login --project=YOUR_PROJECT_ID
```

> 프로젝트 ID 확인: `gcloud projects list`

### 3. Vision API 활성화

```bash
gcloud services enable vision.googleapis.com --project=YOUR_PROJECT_ID
```

## 실행 방법

### uv로 실행 (의존성 자동 설치)

```bash
uv run main.py
```

처음 실행 시 `.venv`가 자동 생성되고 패키지가 설치됩니다.

### 수동으로 venv 설정 후 실행

```bash
uv sync
uv run main.py
```

## 인증 관련 에러 해결

| 에러 | 원인 | 해결 |
|------|------|------|
| `DefaultCredentialsError` | ADC 미설정 | `gcloud auth application-default login` 실행 |
| `quota project is not set` | 프로젝트 미지정 | 로그인 시 `--project` 옵션 추가 |
| `SERVICE_DISABLED` | Vision API 비활성화 | `gcloud services enable vision.googleapis.com` 실행 |
