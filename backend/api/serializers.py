from rest_framework import serializers
from .models import Movie, Review, Genre

class ReviewCreateSerializer(serializers.ModelSerializer):
    movie_title = serializers.CharField(write_only=True)
    movie_year = serializers.IntegerField(write_only=True)
    poster_url = serializers.URLField(required=False, allow_blank=True)
    director = serializers.CharField(required=False, allow_blank=True)
    genres = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )

    class Meta:
        model = Review
        fields = [
            "id",
            "movie_title",
            "movie_year",
            "poster_url",
            "director",
            "genres",
            "rating",
            "review_text",
            "subratings",
            "is_editor_pick",
        ]

    def create(self, validated_data):
        movie_title = validated_data.pop("movie_title")
        movie_year = validated_data.pop("movie_year")
        poster_url = validated_data.pop("poster_url", "")
        director = validated_data.pop("director", "")
        genre_names = validated_data.pop("genres", [])


        movie, created = Movie.objects.get_or_create(
            title=movie_title,
            year=movie_year,
            defaults={
                "poster_url": poster_url,
                "director": director,
            }
        )

        if not created:
            if poster_url:
                movie.poster_url = poster_url
            if director:
                movie.director = director
            movie.save()

        for genre_name in genre_names:
            genre, _ = Genre.objects.get_or_create(name=genre_name.strip())
            movie.genres.add(genre)

        if hasattr(movie, "review"):
            raise serializers.ValidationError(
                {"movie": "This movie already has a review."}
            )

        review = Review.objects.create(movie=movie, **validated_data)
        return review

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "name"]


class MovieSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = [
            "id",
            "title",
            "year",
            "poster_url",
            "director",
            "genres",
        ]

class ReviewCardSerializer(serializers.ModelSerializer):
    # get fields from the movie class
    movie = MovieSerializer(read_only=True)

    class Meta:
        model = Review
        fields = [
            "id",
            "movie",
            "rating",
        ]

    def get_genres(self, obj):
        return [genre.name for genre in obj.movie.genres.all()]

class ReviewSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only=True)

    class Meta:
        model = Review
        fields = [
            "id",
            "movie",
            "rating",
            "review_text",
            "subratings",
            "is_editor_pick",
            "created_at",
        ]