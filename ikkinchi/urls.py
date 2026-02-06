from django.urls import path
from . import views


urlpatterns = [
    path('salom1/', views.Salom1ApiView.as_view()),
    path('salom2/', views.Salom2ApiView.as_view()),
    path('salom3/', views.Salom3ApiView.as_view()),
    path('salom4/', views.Salom4ApiView.as_view()),
    path('salom5/', views.Salom5ApiView.as_view()),
]
