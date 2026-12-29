from django.urls import path
from . import views

app_name = 'answers'

urlpatterns = [
    path('', views.search_view, name='search'),
    path('question/<int:pk>/', views.detail_view, name='detail'),
]