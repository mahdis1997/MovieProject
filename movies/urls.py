from django.urls import path
from .views import HomeView,SeriesDetailView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("series/<int:series_id>/",SeriesDetailView.as_view(),name="series_detail")
]