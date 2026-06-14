<template>
  <section class="page-stack">
    <div class="weather-gen-card">
      <h3>生成天气提醒</h3>
      <p>选择出行线路，按目的地城市生成天气说明并加入通知中心</p>
      <div class="gen-row">
        <select v-model="selectedRouteId">
          <option value="" disabled>请选择线路</option>
          <option v-for="route in routes" :key="route.id" :value="route.id">
            {{ route.title }} — {{ route.city }}
          </option>
        </select>
        <button type="button" class="primary-action" :disabled="!selectedRouteId || generating" @click="handleGenerate">
          {{ generating ? "生成中..." : "生成天气提醒" }}
        </button>
      </div>
    </div>

    <article v-for="notice in notices" :key="notice.id" class="notice-item">
      <div class="notice-type">{{ notice.notice_type_label }}</div>
      <div class="notice-body">
        <h3>{{ notice.title }}</h3>
        <p>{{ notice.content }}</p>
        <template v-if="notice.weather">
          <div class="weather-detail">
            <span class="weather-tag">{{ notice.weather.condition_label }}</span>
            <span>{{ notice.weather.temperature_low }}℃ / {{ notice.weather.temperature_high }}℃</span>
            <span>{{ notice.weather.wind }}</span>
            <span>湿度 {{ notice.weather.humidity }}%</span>
            <span>UV {{ notice.weather.uv_index }}</span>
          </div>
          <p class="weather-advice">{{ notice.weather.advice }}</p>
        </template>
        <span class="notice-meta">{{ notice.route_title }} · {{ formatDate(notice.publish_at) }}</span>
      </div>
      <strong :class="{ sent: notice.is_sent }">{{ notice.is_sent ? "已发送" : "待发送" }}</strong>
    </article>
  </section>
</template>

<script setup>
import { ref } from "vue";
import { travelApi } from "../api/travel";

const props = defineProps({
  notices: { type: Array, required: true },
  routes: { type: Array, required: true },
});

const emit = defineEmits(["weather-generated"]);

const selectedRouteId = ref("");
const generating = ref(false);

async function handleGenerate() {
  if (!selectedRouteId.value || generating.value) return;
  generating.value = true;
  try {
    await travelApi.generateWeatherNotice(selectedRouteId.value);
    selectedRouteId.value = "";
    emit("weather-generated");
  } catch (err) {
    alert("生成失败：" + err.message);
  } finally {
    generating.value = false;
  }
}

function formatDate(value) {
  return new Intl.DateTimeFormat("zh-CN", {
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(value));
}
</script>
