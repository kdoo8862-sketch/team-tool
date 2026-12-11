from django.db import models


class Hospital(models.Model):
    """광고주 병원 한 곳 = DB 테이블의 한 줄(row)"""

    name = models.CharField("병원명", max_length=100)
    region = models.CharField("지역", max_length=50)
    department = models.CharField("진료과", max_length=50)
    monthly_ad_cost = models.PositiveIntegerField("월 광고비(원)", default=0)
    manager = models.CharField("담당자", max_length=30)

    class Meta:
        verbose_name = "광고주 병원"
        verbose_name_plural = "광고주 병원 목록"
        ordering = ["-monthly_ad_cost"]  # 광고비 많은 순으로 정렬

    def __str__(self):
        return self.name
