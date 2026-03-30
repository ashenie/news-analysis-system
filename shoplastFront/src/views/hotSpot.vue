<template>
  <div class="p-6">
    <button
      @click="fetchHotSpotFeatures"
      class="bg-red-500 text-white px-6 py-2 rounded hover:bg-red-600"
    >
      获取爆款新闻特征
    </button>

    <div v-if="error" class="text-red-600 mt-4">{{ error }}</div>

    <div v-if="features.length" class="mt-6">
      <h2 class="text-xl font-bold mb-4">可能成为爆款的新闻特征</h2>
      <table class="min-w-full table-auto border border-gray-300 text-sm">
        <thead class="bg-gray-100">
          <tr>
            <th class="border px-4 py-2">Topic</th>
            <th class="border px-4 py-2">Category</th>
            <th class="border px-4 py-2">标题平均长度</th>
            <th class="border px-4 py-2">正文平均长度</th>
            <th class="border px-4 py-2">爆款数量</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(item, index) in features" :key="index">
            <td class="border px-4 py-2">{{ item.topic }}</td>
            <td class="border px-4 py-2">{{ item.category }}</td>
            <td class="border px-4 py-2">{{ item.avg_title_length }}</td>
            <td class="border px-4 py-2">{{ item.avg_body_length }}</td>
            <td class="border px-4 py-2">{{ item.hot_news_count }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const features = ref([])
const error = ref('')

const fetchHotSpotFeatures = async () => {
  error.value = ''
  features.value = []

  try {
    const res = await axios.get('http://localhost:5000/api/news/hotspot/features')
    features.value = res.data.hot_news_features
  } catch (err) {
    error.value = '获取失败，请检查接口或后端服务是否正常'
    console.error(err)
  }
}
</script>

<style scoped>
table {
  border-collapse: collapse;
}
th, td {
  text-align: center;
}
</style>
