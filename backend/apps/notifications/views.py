from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from apps.routes.models import TravelRoute

from .models import TravelNotice, WeatherReport
from .serializers import TravelNoticeSerializer
from .weather import generate_weather_for_city


class TravelNoticeViewSet(viewsets.ModelViewSet):
    serializer_class = TravelNoticeSerializer

    def get_queryset(self):
        queryset = TravelNotice.objects.select_related("route").prefetch_related("weather_report").all()
        route_id = self.request.query_params.get("route")
        notice_type = self.request.query_params.get("notice_type")
        if route_id:
            queryset = queryset.filter(route_id=route_id)
        if notice_type:
            queryset = queryset.filter(notice_type=notice_type)
        return queryset


@api_view(["POST"])
def generate_weather_notice(request):
    route_id = request.data.get("route")
    if not route_id:
        return Response({"detail": "缺少 route 参数"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        route = TravelRoute.objects.get(pk=route_id)
    except TravelRoute.DoesNotExist:
        return Response({"detail": "线路不存在"}, status=status.HTTP_404_NOT_FOUND)

    city = route.city
    weather_data = generate_weather_for_city(city)

    notice = TravelNotice.objects.create(
        route=route,
        notice_type="weather",
        title=f"{city}出行天气提醒",
        content=weather_data["advice"],
        publish_at=timezone.now(),
        is_sent=False,
    )

    WeatherReport.objects.create(
        notice=notice,
        city=city,
        temperature_high=weather_data["temperature_high"],
        temperature_low=weather_data["temperature_low"],
        condition=weather_data["condition"],
        wind=weather_data["wind"],
        humidity=weather_data["humidity"],
        uv_index=weather_data["uv_index"],
        advice=weather_data["advice"],
    )

    serializer = TravelNoticeSerializer(notice)
    return Response(serializer.data, status=status.HTTP_201_CREATED)
