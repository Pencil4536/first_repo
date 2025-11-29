from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='home'),
    path('aboba/', views.aboba, name="aboba"),
    path('contacts/', views.contacts, name="contacts"),
    path('bootstrap/', views.basics, name="bootstrap"),
    path('sql/', views.sql, name='sql')
]