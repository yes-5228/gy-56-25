from django.db import models

from apps.routes.models import TravelRoute


class TravelNotice(models.Model):
    TYPE_CHOICES = [
        ("assembly", "集合提醒"),
        ("weather", "天气提示"),
        ("packing", "物品清单"),
        ("change", "行程变更"),
    ]

    route = models.ForeignKey(TravelRoute, related_name="notices", on_delete=models.CASCADE)
    notice_type = models.CharField("通知类型", max_length=20, choices=TYPE_CHOICES)
    title = models.CharField("标题", max_length=100)
    content = models.TextField("内容")
    publish_at = models.DateTimeField("发布时间")
    is_sent = models.BooleanField("已发送", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-publish_at", "id"]

    def __str__(self):
        return self.title


class WeatherReport(models.Model):
    CONDITION_CHOICES = [
        ("sunny", "晴天"),
        ("cloudy", "多云"),
        ("overcast", "阴天"),
        ("light_rain", "小雨"),
        ("heavy_rain", "大雨"),
        ("thunderstorm", "雷暴"),
        ("snow", "雪"),
        ("fog", "雾"),
        ("windy", "大风"),
    ]

    notice = models.OneToOneField(
        TravelNotice, related_name="weather_report", on_delete=models.CASCADE
    )
    city = models.CharField("城市", max_length=50)
    temperature_high = models.IntegerField("最高温度(℃)")
    temperature_low = models.IntegerField("最低温度(℃)")
    condition = models.CharField("天气状况", max_length=20, choices=CONDITION_CHOICES)
    wind = models.CharField("风力", max_length=30)
    humidity = models.IntegerField("湿度(%)")
    uv_index = models.IntegerField("紫外线指数", default=0)
    advice = models.TextField("出行建议")
    fetched_at = models.DateTimeField("数据时间", auto_now_add=True)

    class Meta:
        ordering = ["-fetched_at"]

    def __str__(self):
        return f"{self.city} 天气报告"
