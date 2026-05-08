from django.urls import path
from production_order import views 

urlpatterns = [
    path('', views.ProductionOrderListView.as_view(), name='production_order_list'),   
    path('new/', views.ProductionOrderCreateView.as_view(), name='production_order_create'), 
    path('<int:pk>/edit/', views.ProductionOrderUpdateView.as_view(), name='production_order_update'),
    path('<int:pk>/delete/', views.ProductionOrderDeleteView.as_view(), name='production_order_delete'),
]