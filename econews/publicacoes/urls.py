from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('congressos/', views.congressos, name='congressos'),
    path('submissoes/', views.submissoes, name='submissoes'),
    path('cursos/', views.cursos, name='cursos'),
    path('leituras/', views.leituras, name='leituras'),
]