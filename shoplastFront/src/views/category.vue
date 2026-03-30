<template>
  <div class="px-6 py-8 max-w-4xl mx-auto">
    <div class="mb-6 space-y-8">
      <!-- 类别输入框 -->
      <div class="flex flex-col items-center border rounded-md p-6">
        <label class="mb-3 text-xl font-semibold text-gray-700">类别</label>
        <input
          v-model="category"
          placeholder="请输入类别 (如 lifestyle)"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-green-400"
        />
      </div>

      <!-- 粒度选择框 -->
      <div class="flex flex-col items-center border rounded-md p-6">
        <label class="mb-3 text-xl font-semibold text-gray-700">粒度选择</label>
        <select
          v-model="granularity"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-green-400"
        >
          <option value="day">按天</option>
          <option value="month">按月</option>
        </select>
      </div>

      <!-- 按钮 -->
      <button
        @click="fetchData"
        class="block mx-auto bg-green-600 hover:bg-green-700 text-white font-semibold px-10 py-3 rounded-md text-lg transition-colors duration-200"
      >
        获取统计数据
      </button>
    </div>

    <!-- 图表 -->
    <div v-if="chartData.length" class="mt-10">
      <h2 class="text-2xl font-semibold mb-4 text-center text-gray-800">
        新闻数量趋势图
      </h2>
      <div ref="chartRef" style="width: 100%; height: 400px;"></div>
    </div>

    <!-- 错误信息 -->
    <div v-if="error" class="mt-6 text-center text-red-600 font-medium">
      {{ error }}
    </div>
  </div>
</template>




<script setup>
import { ref } from 'vue'
import axios from 'axios'
import * as echarts from 'echarts'

const category = ref('')
const granularity = ref('day')
const chartData = ref([])
const error = ref('')
const chartRef = ref(null)
let chartInstance = null

const fetchData = async () => {
  if (!category.value) {
    error.value = '请输入类别'
    return
  }

  error.value = ''

  try {
    const response = await axios.get('http://localhost:5000/api/category/trend', {
      params: {
        category: category.value,
        granularity: granularity.value
      }
    })

    chartData.value = response.data.data
    renderChart()
  } catch (err) {
    error.value = '数据获取失败'
    console.error('请求出错:', err)
  }
}

const renderChart = () => {
  if (!chartRef.value || chartData.value.length === 0) return

  if (!chartInstance) {
    chartInstance = echarts.init(chartRef.value)
  }

  const periods = chartData.value.map(item => item.period)
  const counts = chartData.value.map(item => item.count)

  const option = {
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: periods },
    yAxis: { type: 'value', name: '新闻数量' },
    series: [
      {
        name: '新闻数量',
        type: 'line',
        data: counts,
        smooth: true
      }
    ]
  }

  chartInstance.setOption(option)
}
</script>

<style scoped>
/* 可选的样式美化 */
</style>
