from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('lessons/', views.lessons, name='lessons'),
    path("vocab/",views.vocab,name='vocab'),
    path("dashboard/",views.dashboard,name='dashboard'),
    path("about/",views.about,name='about')
]