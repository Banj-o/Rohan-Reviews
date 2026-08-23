from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    year = models.IntegerField()
    # Chose URL field so I dont have to save images 
    poster_url = models.URLField(max_length=200, blank=True)
    genres = models.ManyToManyField(Genre, blank=True)
    director = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title


class Review(models.Model):
    # Chose OneToOneField over ForeignKey to efficiently map one to one relations between review and movie
    movie = models.OneToOneField(Movie, on_delete=models.CASCADE, related_name="review")
    rating = models.DecimalField(max_digits=2, decimal_places=1,
                                 validators=[MinValueValidator(0), MaxValueValidator(5)])
    subratings = models.JSONField(default=dict, blank=True)
    review_text = models.TextField()
    is_editor_pick = models.BooleanField(default=False)
    snippet = models.TextField(default="")
    created_at = models.DateTimeField(auto_now_add=True)
    
