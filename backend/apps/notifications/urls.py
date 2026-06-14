from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import TravelNoticeViewSet, generate_weather_notice

router = DefaultRouter()
router.register("", TravelNoticeViewSet, basename="travel-notice")

urlpatterns = [
    path("generate_weather/", generate_weather_notice),
] + router.urls
