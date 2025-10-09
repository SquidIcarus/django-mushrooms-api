from django.urls import path
from .views import MushroomListView

urlpatterns = [
    path('', MushroomListView.as_view()),
]
