from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('about/', views.about, name='about'),
    path('create/', views.create, name='create'),
    path('statistics/', views.statistics, name='statistics'),
    path('calculations/', views.calculations, name='calculations'),
    path('cards/', views.cards_view, name='cards'),
]