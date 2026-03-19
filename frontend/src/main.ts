import { createApp } from 'vue'
import './style.css'
import App from './App.vue'

import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'

const app = createApp(App)   // ✅ 先创建 app

app.use(ElementPlus)         // ✅ 再 use

app.mount('#app')  