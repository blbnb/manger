import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import Login from '../views/Login.vue'
import Dashboard from '../views/Dashboard.vue'
import BooksManagement from '../views/BooksManagement.vue'
import UsersManagement from '../views/UsersManagement.vue'
import OrdersManagement from '../views/OrdersManagement.vue'
import SellerManagement from '../views/SellerManagement.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: Login,
      meta: { requiresAuth: false }
    },
    {
      path: '/',
      name: 'dashboard',
      component: Dashboard,
      meta: { requiresAuth: true }
    },
    {
      path: '/books',
      name: 'books',
      component: BooksManagement,
      meta: { requiresAuth: true }
    },
    {
      path: '/users',
      name: 'users',
      component: UsersManagement,
      meta: { requiresAuth: true }
    },
    {
      path: '/orders',
      name: 'orders',
      component: OrdersManagement,
      meta: { requiresAuth: true }
    },
    {
      path: '/sellers',
      name: 'sellers',
      component: SellerManagement,
      meta: { requiresAuth: true }
    }
  ] as RouteRecordRaw[]
})

router.beforeEach((to, from, next) => {
  const isLoggedIn = localStorage.getItem('isLoggedIn') === 'true'
  const requiresAuth = (to.meta as any).requiresAuth
  
  if (requiresAuth && !isLoggedIn) {
    next('/login')
  } else if (to.path === '/login' && isLoggedIn) {
    next('/')
  } else {
    next()
  }
})

export default router
