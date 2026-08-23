# api/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Homepage data
   # path("home/", views.home_data, name="home-data"),

    # Reviews
    #path("reviews/", views.review_list, name="review-list"),
    path("reviews/create/", views.create_review, name="create-review"),
    path("reviews/<int:review_id>/", views.get_review_detail, name="review-detail"),
    path("reviews/filter/", views.get_reviews, name="get-reviews"),
    #path("reviews/search/", views.movie_search, name="movie-search"),
    #path("movies/<int:movie_id>/predict-review/", views.predict_review, name="predict-review"),

    # Genres
    #path("genres/", views.genre_list, name="genre-list"),
]