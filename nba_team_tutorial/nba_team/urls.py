from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('nba', views.NBATeamView.as_view(), name="nbateamview"),
    path('nba/create', views.NBATeamCreateView.as_view(), name="nbateamcreateview"),
    path('nba/update/<pk>', views.NBATeamUpdateView.as_view(), name="nbateamupdateview")
]