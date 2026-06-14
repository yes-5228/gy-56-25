from django.contrib import admin

from .models import TravelNotice, WeatherReport


@admin.register(TravelNotice)
class TravelNoticeAdmin(admin.ModelAdmin):
    list_display = ("title", "route", "notice_type", "publish_at", "is_sent")
    list_filter = ("notice_type", "is_sent")
    search_fields = ("title", "route__title")


@admin.register(WeatherReport)
class WeatherReportAdmin(admin.ModelAdmin):
    list_display = ("city", "condition", "temperature_high", "temperature_low", "fetched_at")
    list_filter = ("condition", "city")
    search_fields = ("city",)
