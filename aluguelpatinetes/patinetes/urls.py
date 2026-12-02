from django.contrib import admin
from django.urls import path, include

from . import views

from rest_framework.routers import DefaultRouter
from .views import PatineteViewSet


router = DefaultRouter()
router.register(r"patinetes", PatineteViewSet, basename="patinete")

urlpatterns = [
    path('patinetes/resumo/', views.patinetes_resumo),
    path('', include(router.urls))
    ]
