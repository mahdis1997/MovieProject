from django.shortcuts import render
from django.views.generic import TemplateView
from .services import search_series,get_series_detail,get_series_cast,get_series_episodes,group_episodes_by_season
from django.http import Http404


class HomeView(TemplateView):
    template_name = "movies/index.html"
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        query=self.request.GET.get("q","").strip()

        context["query"]=query
        context["series"]=search_series(query) if query else []
        
        return context
    
class SeriesDetailView(TemplateView):
    template_name = "movies/detail.html"
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        series_id = self.kwargs["series_id"]
        series = get_series_detail(series_id)
        
        print("Series ID:", series_id)
        print("API Response:", series)
        if series is None:
            raise Http404("Series not found")
        context["series"]=series
        
        cast = get_series_cast(series_id)
        print("Cast Response:", cast)
        context["cast"] = cast

        episodes = get_series_episodes(series_id)
        context["seasons"] = group_episodes_by_season(episodes)
        return context

  