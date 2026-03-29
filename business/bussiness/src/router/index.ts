import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import Login from '../views/Login.vue'
import Dashboard from '../views/Dashboard.vue'
import MyBooks from '../views/MyBooks.vue'
import AddBook from '../views/AddBook.vue'
import EditBook from '../views/EditBook.vue'
import SalesOrders from '../views/SalesOrders.vue'
import ImportBooks from '../views/ImportBooks.vue'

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
      path: '/my-books',
      name: 'my-books',
      component: MyBooks,
      meta: { requiresAuth: true }
    },
    {
      path: '/add-book',
      name: 'add-book',
      component: AddBook,
      meta: { requiresAuth: true }
    },
    {
      path: '/edit-book/:id',
      name: 'edit-book',
      component: EditBook,
      meta: { requiresAuth: true }
    },
    {
      path: '/sales-orders',
      name: 'sales-orders',
      component: SalesOrders,
      meta: { requiresAuth: true }
    },
    {
      path: '/import-books',
      name: 'import-books',
      component: ImportBooks,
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
