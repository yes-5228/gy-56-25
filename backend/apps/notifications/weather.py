import hashlib
import random
from datetime import datetime

from django.utils import timezone


CITY_WEATHER_PROFILES = {
    "北京": {"base_temp": (18, 32), "conditions": ["sunny", "cloudy", "overcast", "windy"], "wind_range": ("北风2级", "北风5级"), "humidity_range": (25, 65), "uv_range": (4, 9)},
    "上海": {"base_temp": (20, 34), "conditions": ["cloudy", "light_rain", "overcast", "sunny"], "wind_range": ("东南风2级", "东南风4级"), "humidity_range": (55, 85), "uv_range": (3, 8)},
    "广州": {"base_temp": (24, 36), "conditions": ["sunny", "light_rain", "heavy_rain", "thunderstorm"], "wind_range": ("南风1级", "南风3级"), "humidity_range": (65, 92), "uv_range": (5, 10)},
    "成都": {"base_temp": (16, 30), "conditions": ["cloudy", "overcast", "light_rain"], "wind_range": "微风", "humidity_range": (60, 85), "uv_range": (2, 6)},
    "西安": {"base_temp": (15, 35), "conditions": ["sunny", "cloudy", "overcast", "windy"], "wind_range": ("西北风2级", "西北风4级"), "humidity_range": (30, 60), "uv_range": (3, 8)},
    "杭州": {"base_temp": (18, 34), "conditions": ["cloudy", "light_rain", "overcast", "sunny"], "wind_range": ("东风2级", "东风3级"), "humidity_range": (55, 82), "uv_range": (3, 7)},
    "三亚": {"base_temp": (26, 34), "conditions": ["sunny", "light_rain", "thunderstorm"], "wind_range": ("东南风3级", "东南风5级"), "humidity_range": (70, 90), "uv_range": (7, 11)},
    "丽江": {"base_temp": (10, 24), "conditions": ["sunny", "cloudy", "light_rain"], "wind_range": ("西南风2级", "西南风3级"), "humidity_range": (40, 70), "uv_range": (6, 10)},
    "桂林": {"base_temp": (18, 32), "conditions": ["cloudy", "light_rain", "overcast", "sunny"], "wind_range": ("北风1级", "北风3级"), "humidity_range": (60, 88), "uv_range": (3, 7)},
    "哈尔滨": {"base_temp": (-10, 28), "conditions": ["snow", "sunny", "cloudy", "overcast", "windy"], "wind_range": ("西北风3级", "西北风6级"), "humidity_range": (40, 75), "uv_range": (1, 6)},
}

DEFAULT_PROFILE = {"base_temp": (15, 32), "conditions": ["sunny", "cloudy", "overcast", "light_rain"], "wind_range": ("微风", "3级"), "humidity_range": (40, 75), "uv_range": (3, 7)}

CONDITION_LABELS = {
    "sunny": "晴天",
    "cloudy": "多云",
    "overcast": "阴天",
    "light_rain": "小雨",
    "heavy_rain": "大雨",
    "thunderstorm": "雷暴",
    "snow": "雪",
    "fog": "雾",
    "windy": "大风",
}

ADVICE_TEMPLATES = {
    "sunny": "目的地{city}天气晴好，最高{high}℃/最低{low}℃，紫外线指数{uv}。建议做好防晒措施，携带遮阳帽和防晒霜，注意补充水分。",
    "cloudy": "目的地{city}多云，最高{high}℃/最低{low}℃，湿度{humidity}%。体感较为舒适，建议携带薄外套以备温差变化。",
    "overcast": "目的地{city}阴天，最高{high}℃/最低{low}℃，可能有降水。建议随身携带雨具，关注天气变化。",
    "light_rain": "目的地{city}有小雨，最高{high}℃/最低{low}℃，湿度{humidity}%。出行请携带雨伞，路面湿滑注意安全，建议穿防滑鞋。",
    "heavy_rain": "目的地{city}有大雨，最高{high}℃/最低{low}℃。强烈建议减少户外活动，如必须出行请携带雨具，远离低洼地带，关注气象预警。",
    "thunderstorm": "目的地{city}有雷暴天气，最高{high}℃/最低{low}℃。请避免户外活动，远离空旷地带和高大建筑物，不要在树下避雨。",
    "snow": "目的地{city}有降雪，最高{high}℃/最低{low}℃。请注意保暖防寒，路面可能结冰，建议穿防滑靴，驾车需安装防滑链。",
    "fog": "目的地{city}有雾，能见度较低。出行请注意交通安全，驾车需开启雾灯，保持车距，减速慢行。",
    "windy": "目的地{city}风力较大，{wind}。请注意防风保暖，避免在广告牌、临时搭建物下停留，户外活动注意安全。",
}


def _seed_from_city_date(city):
    today = timezone.now().strftime("%Y%m%d")
    raw = f"{city}-{today}"
    return int(hashlib.md5(raw.encode()).hexdigest(), 16)


def generate_weather_for_city(city):
    profile = CITY_WEATHER_PROFILES.get(city, DEFAULT_PROFILE)
    seed = _seed_from_city_date(city)
    rng = random.Random(seed)

    low = rng.randint(profile["base_temp"][0], profile["base_temp"][1] - 5)
    high = low + rng.randint(5, 12)
    condition = rng.choice(profile["conditions"])

    if isinstance(profile["wind_range"], tuple):
        wind = rng.choice(profile["wind_range"])
    else:
        wind = profile["wind_range"]

    humidity = rng.randint(profile["humidity_range"][0], profile["humidity_range"][1])
    uv_index = rng.randint(profile["uv_range"][0], profile["uv_range"][1])

    advice = ADVICE_TEMPLATES[condition].format(
        city=city, high=high, low=low, humidity=humidity, uv=uv_index, wind=wind
    )

    return {
        "city": city,
        "temperature_high": high,
        "temperature_low": low,
        "condition": condition,
        "condition_label": CONDITION_LABELS[condition],
        "wind": wind,
        "humidity": humidity,
        "uv_index": uv_index,
        "advice": advice,
    }
