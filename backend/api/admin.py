
# Register your models here. 
from django.contrib import admin
from .models import Movie, Review, Genre

admin.site.register(Movie)
admin.site.register(Review)
admin.site.register(Genre)