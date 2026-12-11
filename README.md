# 광고주 병원 관리 (Django 미니 앱)

광고주 병원(병원명 · 지역 · 진료과 · 월 광고비 · 담당자)을 admin에서 입력하고, 목록을 표와 JSON으로 확인하는 연습용 Django 앱입니다.

| 주소 | 내용 |
|---|---|
| `/admin/` | 병원 데이터 입력·수정 (Django admin) |
| `/hospitals/` | 병원 목록 표 (광고비 많은 순, 합계 표시) |
| `/api/hospitals/` | 병원 목록 JSON API (GET 전용) |

## 실행 방법

Python 3.10 이상이 필요합니다.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

브라우저에서 http://127.0.0.1:8000/admin/ 로 로그인해 병원을 추가한 뒤 http://127.0.0.1:8000/hospitals/ 를 열어 보세요.

## 테스트

```bash
python manage.py test hospitals
```

## 파일 구조

```
config/settings.py   설정 (앱 등록, 한국어/서울 시간)
config/urls.py       주소표: /admin/, /hospitals/, /api/hospitals/
hospitals/models.py  Hospital 모델
hospitals/admin.py   admin 등록
hospitals/views.py   hospital_list(HTML), hospital_list_api(JSON)
hospitals/urls.py    /hospitals/ 아래 주소표
hospitals/templates/hospitals/hospital_list.html   목록 표 템플릿
hospitals/tests.py   테스트
```

## 참고

`SECRET_KEY`는 환경변수 `DJANGO_SECRET_KEY`에서 읽습니다. 설정하지 않으면 로컬 개발 전용 키를 사용하므로, 실제 배포 시에는 반드시 환경변수를 설정하고 `DEBUG = False`로 바꾸세요.
