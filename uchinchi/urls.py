from django.urls import path, include 
from . import views
from rest_framework.routers import DefaultRouter

r = DefaultRouter()

r.register(r'salom1', views.Salom1ViewSet)
r.register(r'salom2', views.Salom2ViewSet)
r.register(r'salom3', views.Salom3ViewSet)
r.register(r'salom4', views.Salom4ViewSet)
r.register(r'salom5', views.Salom5ViewSet)


urlpatterns = [
    path('', include(r.urls))
]