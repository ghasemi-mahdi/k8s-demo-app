import { loadConfig } from './config'
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import './style.css'

loadConfig().then(() => {
  createApp(App)
    .use(router)
    .mount('#app')
})
