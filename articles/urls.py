from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.article_form, name='article_form'),
    path('browse/', views.browse_by_category, name='browse'),
    path('stats/', views.stats, name='stats'),
    path('delete/<str:article_id>/', views.delete_article_view, name='delete_article'),
]
