import { createRouter, createWebHistory } from 'vue-router'

import HomeView from '../views/HomeView.vue'
import AboutView from '../views/AboutView.vue'
import ContactView from '../views/ContactView.vue'
import FeedbackView from '../views/FeedbackView.vue'

const routes = [
  { path: '/',          name: 'home',     component: HomeView },
  { path: '/about',     name: 'about',    component: AboutView },
  { path: '/contact',   name: 'contact',  component: ContactView },
  { path: '/feedback',  name: 'feedback', component: FeedbackView },
]

const router = createRouter({
  history: createWebHistory(),   // assumes app is served at /
  routes,
})

export default router
