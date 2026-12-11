from django.contrib import admin

from .models import Hospital


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ("name", "region", "department", "monthly_ad_cost", "manager")
    list_filter = ("region", "department", "manager")
    search_fields = ("name",)
