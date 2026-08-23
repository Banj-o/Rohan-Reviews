from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Movie, Review, Genre
from django.core.paginator import Paginator
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import ReviewCreateSerializer, ReviewSerializer, ReviewCardSerializer

ALLOWED_IPS = [
    "192.168.68.56",
]

@api_view(["POST"])
def create_review(request):
    serializer = ReviewCreateSerializer(data=request.data)

    if serializer.is_valid():
        review = serializer.save()
        return Response(
            {
                "message": "Review created successfully.",
                "review_id": review.id,
                "movie_id": review.movie.id,
                "movie_title": review.movie.title,
            },
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def get_review_detail(request, review_id):
    review = get_object_or_404(
        Review.objects
        .select_related("movie")
        .prefetch_related("movie__genres"),
        id = review_id
    )

    serializer = ReviewSerializer(review)
    return Response(serializer.data)

@api_view(["GET"])
def get_reviews(request):
    genre = request.GET.get("genre")
    sort = request.GET.get("sort")
    year = request.GET.get("year")
    director = request.GET.get("director")
    editor_pick = request.GET.get("editor_pick")
    search = request.GET.get("search")

    queryset = Review.objects.select_related("movie").prefetch_related("movie__genres")


    if genre:
        queryset = queryset.filter(movie__genres__name__iexact=genre)

    if year:
        try:
            year = int(year)
        except ValueError:
            return Response(
                {
                    "error": "Year must be number",
                    "status": 400
                }
            )
        queryset = queryset.filter(movie__year=year)

    if director:
        queryset = queryset.filter(movie__director=director)

    if editor_pick == "true":
        queryset = queryset.filter(editor_pick=True)

    if search:
        queryset = queryset.filter(movie__title__icontains=search)
    
    if sort == "highest" or not sort:
        queryset = queryset.order_by("-rating")
    elif sort == "lowest":
        queryset = queryset.order_by("rating")
    elif sort == "newest":
        queryset = queryset.order_by("-created_at")
    elif sort == "oldest":
        queryset = queryset.order_by("created_at")
    else:
        return Response({
            "error": "invalid sort parameter",
            "status": 400
        })

    # Serialize only a set amount of reviews for latency
    try:
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))
    except ValueError:
        return Response(
                {
                    "error": "Page / Page size must be number",
                    "status": 400
                }
            )

    if page_size > 50:
        return Response(
            {
                "error": "Page size cannot be bigger than 50",
                "status": 400
            }
        )
    
    paginator = Paginator(queryset, page_size)
    page_obj = paginator.get_page(page)

    serializer = ReviewCardSerializer(page_obj.object_list, many=True)

    return Response({
        "count": paginator.count,
        "total_pages": paginator.num_pages,
        "current_page": page_obj.number,
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
        "results": serializer.data,
        "status": 201
    })