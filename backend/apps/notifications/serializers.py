from rest_framework import serializers

from .models import TravelNotice, WeatherReport


class WeatherReportSerializer(serializers.ModelSerializer):
    condition_label = serializers.CharField(source="get_condition_display", read_only=True)

    class Meta:
        model = WeatherReport
        fields = [
            "city",
            "temperature_high",
            "temperature_low",
            "condition",
            "condition_label",
            "wind",
            "humidity",
            "uv_index",
            "advice",
            "fetched_at",
        ]


class TravelNoticeSerializer(serializers.ModelSerializer):
    route_title = serializers.CharField(source="route.title", read_only=True)
    notice_type_label = serializers.CharField(source="get_notice_type_display", read_only=True)
    weather = serializers.SerializerMethodField()

    class Meta:
        model = TravelNotice
        fields = [
            "id",
            "route",
            "route_title",
            "notice_type",
            "notice_type_label",
            "title",
            "content",
            "publish_at",
            "is_sent",
            "created_at",
            "weather",
        ]

    def get_weather(self, obj):
        try:
            report = obj.weather_report
            return WeatherReportSerializer(report).data
        except WeatherReport.DoesNotExist:
            return None
