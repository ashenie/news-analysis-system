<template>
  <div class="p-6 max-w-3xl mx-auto">
    <!-- 新闻 ID 输入框 -->
    <div class="mb-4 flex flex-col items-center border rounded p-4">
      <label class="mb-2 text-xl font-semibold">新闻 ID:</label>
      <input
        v-model="newsId"
        placeholder="请输入新闻 ID"
        class="border p-3 rounded w-3/4 text-lg text-center"
      />
    </div>

    <!-- granularity 选择框 -->
    <div class="mb-4 flex flex-col items-center border rounded p-4">
      <label class="mb-2 text-xl font-semibold">粒度选择:</label>
      <select v-model="granularity" class="border p-3 rounded w-3/4 text-lg text-center">
        <option value="day">按天</option>
        <option value="month">按月</option>
      </select>
    </div>

    <!-- 确定按钮 -->
    <div class="flex justify-end mb-6">
      <button
        @click="fetchData"
        class="bg-blue-500 text-white px-6 py-2 rounded shadow hover:bg-blue-600"
      >
        确定
      </button>
    </div>

    <!-- 图表区域 -->
    <div v-if="chartData.length">
      <h2 class="text-lg font-bold mb-2 text-center">点击量与停留时间趋势</h2>
      <div ref="chartRef" style="width: 100%; height: 400px;"></div>
    </div>

    <!-- 错误信息 -->
    <div v-if="error" class="text-red-500 mt-4 text-center">{{ error }}</div>
  </div>
</template>


<script setup>
import { ref } from 'vue'
import axios from 'axios'
import * as echarts from 'echarts'

const newsId = ref('')
const granularity = ref('')
const chartData = ref([])
const error = ref('')
const chartRef = ref(null)
let chartInstance = null

const fetchData = async () => {
  if (!newsId.value) {
    error.value = '请输入新闻 ID'
    return
  }
  error.value = ''

  try {
    const response = await axios.get(
      `http://localhost:5000/api/news/${newsId.value}/lifecycle`,
      { params: { granularity: granularity.value } }
    )
    chartData.value = response.data.data
    renderChart()
  } catch (err) {
    error.value = '数据获取失败'
    console.error('请求出错:', err)
    if (err.response) {
      console.error('响应内容:', err.response.data)
    }
  }
}

const renderChart = () => {
  if (!chartRef.value) return
  if (!chartInstance) {
    chartInstance = echarts.init(chartRef.value)
  }

  const periods = chartData.value.map(item => item.period)
  const clicks = chartData.value.map(item => item.clicks)
  const dwellTimes = chartData.value.map(item => item.dwelltime)

  const option = {
    tooltip: { trigger: 'axis' },
    legend: { data: ['点击量', '停留时间'] },
    xAxis: { type: 'category', data: periods },
    yAxis: { type: 'value' },
    series: [
      {
        name: '点击量',
        type: 'line',
        data: clicks
      },
      {
        name: '停留时间',
        type: 'line',
        data: dwellTimes
      }
    ]
  }

  chartInstance.setOption(option)
}
</script>

<style scoped>
/* 添加响应式居中美化 */
</style>



