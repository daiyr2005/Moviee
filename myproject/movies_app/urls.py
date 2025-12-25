from rest_framework import  routers
from  django.urls import path, include
from .views import (
    UserProfileViewSet, CountryListAPIView, CountryDetailAPIView, DirectorListAPIView,DirectorDetailAPIView, ActorViewSet,
    GenreViewSet, MoviesDetailAPIView,MoviesListAPIView, MovieLanguagesViewSet, MomentsViewSet,
    RatingViewSet, FavoriteViewSet, FavoriteMovieViewSet, HistoryViewSet, RegisterView, LoginView, LogoutView,
)

router = routers.SimpleRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'actors', ActorViewSet)
router.register(r'genres', GenreViewSet)
router.register(r'movie-languages', MovieLanguagesViewSet)
router.register(r'moments', MomentsViewSet)
router.register(r'ratings', RatingViewSet)
router.register(r'favorites', FavoriteViewSet)
router.register(r'favorite-movies', FavoriteMovieViewSet)
router.register(r'history', HistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('movies/', MoviesListAPIView.as_view(), name='movies_list'),
    path('movies/<int:pk>/', MoviesDetailAPIView.as_view(), name='movies_detail'),
    path('country/', CountryListAPIView.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailAPIView.as_view(), name='country_detail'),
    path('director/', DirectorListAPIView.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailAPIView.as_view(), name='director_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),

]