from django.urls import path
from . import views

urlpatterns = [
    path("perfil/<int:perfil_id>/", views.perfil_detalle, name="perfil_detalle"),
]
