import { createRouter, createWebHistory } from 'vue-router'
import Category from '../views/category.vue'
import HotSpot from '../views/hotSpot.vue'
import NewsLifeCycle from '../views/newsLifeCycle.vue'
import Recommend from '../views/recommend.vue'
import States from '../views/states.vue'
import UserInterest from '../views/userInterest.vue'
import MainPage from '../views/MainPage.vue'

const routes = [
  { path: '/', redirect: '/news-life-cycle' },
  {
    path: '/main',
    component: MainPage,
    children: [
      { path: '/news-life-cycle', component: NewsLifeCycle },
      { path: '/category', component: Category }, // 默认显示仪表盘
      { path: '/hot-spot', component: HotSpot },  // 个人中心
      { path: '/recommend', component: Recommend },  // 新闻检测
      { path: '/states', component: States }, // 历史检测
      { path: '/user-interest', component: UserInterest},
    ]
  },
  
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
