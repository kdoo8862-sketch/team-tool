from django.contrib import admin
from django.test import TestCase

from .models import Hospital


class HospitalListTest(TestCase):
    def test_empty_list(self):
        res = self.client.get("/hospitals/")
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "아직 등록된 병원이 없습니다")

    def test_list_shows_table(self):
        Hospital.objects.create(name="밝은눈안과", region="서울 강남", department="안과",
                                monthly_ad_cost=1500000, manager="김담당")
        Hospital.objects.create(name="튼튼정형외과", region="부산", department="정형외과",
                                monthly_ad_cost=800000, manager="이담당")
        res = self.client.get("/hospitals/")
        self.assertContains(res, "밝은눈안과")
        self.assertContains(res, "1,500,000원")
        self.assertContains(res, "2,300,000원")  # 합계
        self.assertContains(res, "총 2곳")

    def test_registered_in_admin(self):
        self.assertTrue(admin.site.is_registered(Hospital))


class HospitalApiTest(TestCase):
    def test_empty(self):
        res = self.client.get("/api/hospitals/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res["Content-Type"], "application/json; charset=utf-8")
        self.assertEqual(res.json(), {"count": 0, "total_monthly_ad_cost": 0, "hospitals": []})

    def test_list(self):
        Hospital.objects.create(name="튼튼정형외과", region="부산", department="정형외과",
                                monthly_ad_cost=800000, manager="이담당")
        Hospital.objects.create(name="밝은눈안과", region="서울 강남", department="안과",
                                monthly_ad_cost=1500000, manager="김담당")
        res = self.client.get("/api/hospitals/")
        data = res.json()
        self.assertEqual(data["count"], 2)
        self.assertEqual(data["total_monthly_ad_cost"], 2300000)
        # models.py의 ordering 덕분에 광고비 많은 순
        self.assertEqual([h["name"] for h in data["hospitals"]], ["밝은눈안과", "튼튼정형외과"])
        self.assertEqual(set(data["hospitals"][0]),
                         {"id", "name", "region", "department", "monthly_ad_cost", "manager"})
        self.assertIn("밝은눈안과", res.content.decode())  # 한글이 \u 이스케이프 없이 그대로

    def test_post_not_allowed(self):
        res = self.client.post("/api/hospitals/")
        self.assertEqual(res.status_code, 405)
