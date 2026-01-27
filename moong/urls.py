from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^meeting/<int:meeting_id>/participate/', views.toggle_participation, name='toggle_participation'),
]