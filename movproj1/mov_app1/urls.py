from django.urls import path
from . import views
urlpatterns = [
    path('movie_methods/',views.movie_methods,name='movie_methods')
]