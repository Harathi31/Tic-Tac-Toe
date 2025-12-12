from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('game/<int:game_id>/', views.game_view, name='game_view'),
    path('api/create/', views.api_create_game, name='api_create_game'),
    path('api/move/', views.api_make_move, name='api_make_move'),
]
