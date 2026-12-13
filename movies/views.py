from django.shortcuts import render
from django.views.generic import TemplateView
from .services import search_series


class HomeView(TemplateView):
    template_name = "movies/index.html"
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        query=self.request.GET.get("q","").strip()
        
        context["query"]=query
        context["series"]=search_series(query) if query else []
        
        return context