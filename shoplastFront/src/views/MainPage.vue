<template>
  <div class="main-container">
    <!-- 左侧边栏 -->
    <aside class="sidebar">
      <nav>
        <ul>
          <li><router-link to="/news-life-cycle">新闻生命周期</router-link></li>
          <li><router-link to="/category">新闻类别统计</router-link></li>
          <li><router-link to="/user-interest">用户兴趣</router-link></li>
          <li><router-link to="/states">组合查询</router-link></li>
          <li><router-link to="/hot-spot">爆款新闻</router-link></li>
          <li><router-link to="/recommend">个性推荐</router-link></li>          
        </ul>
      </nav>
    </aside>

    <!-- 右侧内容区域 -->
    <main class="content">
      <router-view />
    </main>
  </div>
</template>

<script setup>
// 无需额外逻辑，目前只作为布局容器
</script>

<style scoped>
.main-container {
  display: flex;
  height: 100vh;
  font-family: Arial, sans-serif;
}

.sidebar {
  width: 200px;
  background-color: #2c3e50;
  color: white;
  padding-top: 20px;
}

.sidebar ul {
  list-style-type: none;
  padding-left: 0;
}

.sidebar li {
  margin: 10px 0;
  padding: 10px 20px;
}

.sidebar a {
  color: white;
  text-decoration: none;
}

.sidebar a.router-link-active {
  font-weight: bold;
  background-color: #1abc9c;
  border-radius: 4px;
}

.content {
  flex: 1;
  padding: 20px;
  background-color: #f9f9f9;
}
</style>
