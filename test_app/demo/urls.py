"""
URLs para o aplicativo demo
"""

from django.urls import path
from . import views

app_name = 'demo'

urlpatterns = [
    # Página inicial
    path('', views.index, name='index'),
    
    # Produtos
    path('produtos/', views.produto_list, name='produto_list'),
    path('produtos/criar/', views.produto_create, name='produto_create'),
    path('produtos/<int:pk>/editar/', views.produto_update, name='produto_update'),
    
    # Clientes
    path('clientes/', views.cliente_list, name='cliente_list'),
    path('clientes/criar/', views.cliente_create, name='cliente_create'),
    path('clientes/<int:pk>/editar/', views.cliente_update, name='cliente_update'),
    
    # Pedidos
    path('pedidos/', views.pedido_list, name='pedido_list'),
    path('pedidos/criar/', views.pedido_create, name='pedido_create'),
    path('pedidos/<int:pk>/editar/', views.pedido_update, name='pedido_update'),
    
    # Demonstrações especiais
    path('produto-multiple/', views.produto_multiple_demo, name='produto_multiple_demo'),
    path('ajax-demo/', views.ajax_demo, name='ajax_demo'),
    path('with-info-demo/', views.with_info_demo, name='with_info_demo'),
    
    # API para AJAX
    path('api/produtos/search/', views.api_produtos_search, name='api_produtos_search'),
    path('api/clientes/search/', views.api_clientes_search, name='api_clientes_search'),
    path('api/produtos/info/', views.api_produtos_info, name='api_produtos_info'),
    path('api/clientes/info/', views.api_clientes_info, name='api_clientes_info'),
    
    # Utilitários
    path('create-demo-data/', views.create_demo_data, name='create_demo_data'),
]
