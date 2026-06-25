import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router';

// Componentes carregados imediatamente na inicialização
import Catalogo from '../views/Catalogo.vue';
import Login from '../views/Login.vue';
import Carrinho from '../views/Carrinho.vue';

const routes: Array<RouteRecordRaw> = [
  {
    path: '/',
    name: 'Catalogo',
    component: Catalogo
  },
  {
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/carrinho',
    name: 'Carrinho',
    component: Carrinho
  },
  // Rotas Administrativas com LAZY-LOADING (Otimização didática de Engenharia de Software)
  {
    path: '/admin/produtos',
    name: 'AdminProdutos',
    component: () => import('../views/admin/AdminProdutos.vue')
  },
  {
    path: '/admin/produtos/novo',
    name: 'NovoProduto',
    component: () => import('../views/admin/ProdutoForm.vue')
  },
  {
    path: '/admin/produtos/editar/:id',
    name: 'EditarProduto',
    component: () => import('../views/admin/ProdutoForm.vue'),
    props: true // Passa o parâmetro :id dinamicamente como prop do componente
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;
