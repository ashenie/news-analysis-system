<template>
  <div class="p-6 max-w-3xl mx-auto">
    <div class="space-y-4 mb-6">
      <div>
        <label class="block text-sm font-medium mb-1">用户 ID：</label>
        <input
          v-model="userId"
          placeholder="请输入用户 ID"
          class="w-full border p-2 rounded"
        />
      </div>

      <div>
        <label class="block text-sm font-medium mb-1">推荐数量：</label>
        <input
          v-model.number="limit"
          type="number"
          placeholder="推荐数量"
          class="w-full border p-2 rounded"
        />
      </div>

      <button
        @click="fetchRecommendations"
        class="bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
      >
        获取推荐新闻
      </button>
    </div>

    <div v-if="error" class="text-red-600">{{ error }}</div>

    <div v-if="recommendations.length">
      <h2 class="text-xl font-bold mb-4">推荐结果</h2>
      <ul class="space-y-4">
        <li
          v-for="(item, index) in recommendations"
          :key="index"
          class="border rounded p-4 shadow-sm"
        >
          <div class="font-semibold text-lg">{{ item.Headline }}</div>
          <div class="text-sm text-gray-600 mt-1">Topic: {{ item.Topic }}</div>
          <div class="text-sm text-gray-600">Category: {{ item.Category }}</div>
          <div class="text-sm text-gray-600">News ID: {{ item.NewsId }}</div>
        </li>
      </ul>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const userId = ref('')
const limit = ref(5)
const recommendations = ref([])
const error = ref('')

const fetchRecommendations = async () => {
  if (!userId.value || !limit.value || limit.value <= 0) {
    error.value = '请输入有效的用户 ID 和推荐数量'
    return
  }

  error.value = ''
  recommendations.value = []

  try {
    const response = await axios.get('http://localhost:5000/api/recommend', {
      params: {
        user_id: userId.value,
        limit: limit.value,
      },
    })

    recommendations.value = response.data.recommendations
  } catch (err) {
    error.value = '获取推荐失败，请检查后端服务是否正常'
    console.error(err)
  }
}
</script>

<style scoped>
input {
  outline: none;
}
</style>

