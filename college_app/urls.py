from django.urls import path
from . import views

urlpatterns = [
    path('', views.reviews_dashboard, name='reviews_dashboard'),
    path('login/', views.login_view, name='login_page'),
    path('logout/', views.logout_view, name='logout_view'),
    path('reviews/', views.reviews_dashboard, name='reviews_dashboard_alt'),
    path('reviews/list/', views.reviews_list, name='reviews_list'),
]
