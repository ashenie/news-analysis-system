<template>
  <div class="p-6 max-w-3xl mx-auto">
    <!-- 输入表单区域 -->
    <div class="space-y-6 mb-6">
      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">User ID（可选）</label>
        <input
          v-model="user_id"
          placeholder="User ID（可选）"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">User IDs（可选，多个用户用逗号分隔）</label>
        <input
          v-model="user_ids"
          placeholder="User IDs（多个用逗号分隔）"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">Topic（可选）</label>
        <input
          v-model="topic"
          placeholder="Topic（可选）"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">开始日期（如 2019-06-13）</label>
        <input
          v-model="start_date"
          placeholder="开始日期"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">结束日期（如 2019-06-15）</label>
        <input
          v-model="end_date"
          placeholder="结束日期"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">粒度选择</label>
        <select
          v-model="granularity"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        >
          <option value="day">按天</option>
          <option value="month">按月</option>
        </select>
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">Title 最小长度（可选）</label>
        <input
          v-model="title_min"
          placeholder="Title 最小长度"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">Title 最大长度（可选）</label>
        <input
          v-model="title_max"
          placeholder="Title 最大长度"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">Body 最小长度（可选）</label>
        <input
          v-model="body_min"
          placeholder="Body 最小长度"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <div class="flex flex-col items-center border rounded-md p-4">
        <label class="mb-2 text-xl font-semibold text-gray-700">Body 最大长度（可选）</label>
        <input
          v-model="body_max"
          placeholder="Body 最大长度"
          class="w-3/4 border border-gray-300 rounded-md px-4 py-2 text-lg text-center focus:outline-none focus:ring-2 focus:ring-blue-400"
        />
      </div>

      <button
        @click="fetchData"
        class="bg-blue-600 text-white px-6 py-3 rounded w-3/4 block mx-auto text-lg font-semibold hover:bg-blue-700 transition"
      >
        查询并绘制图像
      </button>
    </div>

    <!-- 图表展示区域 -->
    <div v-if="chartData.length">
      <h2 class="text-lg font-bold mb-2 text-center">查询统计图</h2>
      <div ref="chartRef" style="width: 100%; height: 400px;"></div>
    </div>

    <!-- 错误信息 -->
    <div v-if="error" class="text-red-600 mt-4 text-center">{{ error }}</div>
  </div>
</template>


<script setup>
import { ref, nextTick } from 'vue'
import axios from 'axios'
import * as echarts from 'echarts'

// 表单绑定参数
const user_id = ref('')
const user_ids = ref('')
const topic = ref('')
const start_date = ref('')
const end_date = ref('')
const granularity = ref('day')
const title_min = ref('')
const title_max = ref('')
const body_min = ref('')
const body_max = ref('')

// 图表数据与状态
const chartData = ref([])
const error = ref('')
const chartRef = ref(null)
let chartInstance = null

// 获取数据并渲染图表
const fetchData = async () => {
  error.value = ''
  chartData.value = []

  try {
    const response = await axios.get('http://localhost:5000/api/query/stats', {
      params: {
        user_id: user_id.value,
        user_ids: user_ids.value,
        topic: topic.value,
        start_date: start_date.value,
        end_date: end_date.value,
        granularity: granularity.value,
        title_min: title_min.value,
        title_max: title_max.value,
        body_min: body_min.value,
        body_max: body_max.value
      }
    })

    chartData.value = response.data.data
    await nextTick()
    renderChart()
  } catch (err) {
    error.value = '数据获取失败'
    console.error(err)
  }
}

// 渲染图表
const renderChart = () => {
  if (!chartRef.value || chartData.value.length === 0) return

  if (chartInstance) {
    chartInstance.dispose() // 清除旧图表
  }

  chartInstance = echarts.init(chartRef.value)

  const periods = chartData.value.map(item => item.period)
  const counts = chartData.value.map(item => item.count)

  const option = {
    tooltip: { trigger: 'axis' },
    xAxis: { type: 'category', data: periods },
    yAxis: { type: 'value', name: '数量' },
    series: [
      {
        name: '统计数量',
        type: 'line',
        data: counts,
        smooth: true,
        areaStyle: {}
      }
    ]
  }

  chartInstance.setOption(option)
}
</script>

<style scoped>
/* 确保图表容器能正常显示 */
html, body, #app {
  height: 100%;
}
</style>


