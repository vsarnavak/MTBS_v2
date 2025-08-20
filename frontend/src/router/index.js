import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'
import AdminLogin from '../views/AdminLogin.vue'
import AdminView from '../views/AdminView.vue'
import addVenue from '../views/addVenue.vue'
import editVenue from '../views/editVenue.vue'
import addShow from '../views/addShow.vue'
import editShow from '../views/editShow.vue'
import bookShow from '../views/bookShow.vue'
import SearchView from '../views/SearchView.vue'
import ProfileView from '../views/ProfileView.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: HomeView
  },
  {
    path: '/login',
    name: 'Login',
    component: LoginView
  },
  {
    path: '/signup',
    name: 'Signup',
    component: SignupView
  },
  {
    path: '/admin_login',
    name: 'AdminLogin',
    component: AdminLogin
  },
  {
    path: '/admin',
    name: 'AdminView',
    component: AdminView
  },
  {
    path: '/add_venue',
    name: 'addVenue',
    component: addVenue
  },
  {
    path: '/edit_venue/:venue_id',
    name: 'editVenue',
    component: editVenue
  },
  {
    path: '/add_show/:venue_id',
    name: 'addShow',
    component: addShow
  },
  {
    path: '/edit_show/:show_id',
    name: 'editShow',
    component: editShow
  },
  {
    path: '/book_show/:show_id',
    name: 'bookShow',
    component: bookShow
  },
  {
    path: '/search/:search_value',
    name: 'SearchView',
    component: SearchView
  },
  {
    path: '/profile',
    name: 'ProfileView',
    component: ProfileView
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

export default router
