from django.urls import path
from . import views
urlpatterns = [
    path('', views.news_home, name='news_home'),
    path('create', views.create, name='create'),
    path('<int:pk>/', views.article_detail, name='article_detail')
]