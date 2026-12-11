from django.db.models import Sum
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET

from .models import Hospital


def hospital_list(request):
    # 1) models: DB에서 병원 전부 가져오기
    hospitals = Hospital.objects.all()
    total_cost = hospitals.aggregate(total=Sum("monthly_ad_cost"))["total"] or 0

    # 2) templates: 가져온 데이터를 HTML 파일에 넘겨서 그리기
    return render(request, "hospitals/hospital_list.html", {
        "hospitals": hospitals,
        "total_cost": total_cost,
    })


@require_GET  # 조회 전용: GET 말고 다른 방식(POST 등)으로 오면 405 에러
def hospital_list_api(request):
    # 1) models: 병원 목록을 dict(사전) 목록으로 가져오기 → JSON으로 바꾸기 쉬운 형태
    hospitals = list(
        Hospital.objects.values(
            "id", "name", "region", "department", "monthly_ad_cost", "manager"
        )
    )

    # 2) 템플릿 대신 JsonResponse: 파이썬 dict를 JSON 글자로 바꿔서 응답
    return JsonResponse(
        {
            "count": len(hospitals),
            "total_monthly_ad_cost": sum(h["monthly_ad_cost"] for h in hospitals),
            "hospitals": hospitals,
        },
        json_dumps_params={"ensure_ascii": False},  # 한글을 병... 대신 그대로 보이게
        content_type="application/json; charset=utf-8",  # 브라우저가 한글을 깨뜨리지 않게
    )
