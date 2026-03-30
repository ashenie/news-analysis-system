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
        <label class="block text-sm font-medium mb-1">粒度：</label>
        <select v-model="granularity" class="w-full border p-2 rounded">
          <option value="day">按日</option>
          <option value="month">按月</option>
        </select>
      </div>

      <button
        @click="fetchInterestData"
        class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
      >
        获取兴趣数据
      </button>
    </div>

    <div v-if="error" class="text-red-600 mb-4">{{ error }}</div>

    <div v-if="interestData.length" class="overflow-x-auto">
      <table class="min-w-full table-auto border-collapse border border-gray-300">
        <thead class="bg-gray-100">
          <tr>
            <th class="border border-gray-300 px-4 py-2 text-left">时间</th>
            <th class="border border-gray-300 px-4 py-2 text-left">类别</th>
            <th class="border border-gray-300 px-4 py-2 text-left">数量</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(item, index) in interestData" :key="index">
            <td class="border border-gray-300 px-4 py-2">{{ item.period }}</td>
            <td class="border border-gray-300 px-4 py-2">{{ item.category }}</td>
            <td class="border border-gray-300 px-4 py-2">{{ item.count }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const userId = ref('')
const granularity = ref('day')
const interestData = ref([])
const error = ref('')

const fetchInterestData = async () => {
  if (!userId.value) {
    error.value = '请输入用户 ID'
    return
  }

  error.value = ''
  interestData.value = []

  try {
    const response = await axios.get('http://localhost:5000/api/user/interest', {
      params: {
        user_id: userId.value,
        granularity: granularity.value
      }
    })

    // 时间降序排序
    interestData.value = response.data.data.sort(
      (a, b) => new Date(b.period) - new Date(a.period)
    )
  } catch (err) {
    error.value = '获取数据失败，请检查后端服务或网络连接'
    console.error(err)
  }
}
</script>

<style scoped>
input,
select {
  outline: none;
}
</style>



