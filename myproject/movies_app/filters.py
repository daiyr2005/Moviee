from django_filters import FilterSet
from .models import Movie

class MovieFilter(FilterSet):
    class Meta:
        model = Movie
        fields = {
            "country": ["exact"],          # фильтрация по стране
            "year": ["gte", "lte"],        # фильтрация по году (от и до)
            "genre": ["exact"],            # фильтрация по жанру
            "status_movie": ["exact"],     # фильтрация по статусу
            "actor": ["exact"],            # фильтрация по актёру (если FK/M2M)
            "director": ["exact"],         # фильтрация по режиссёру (если FK/M2M)
        }