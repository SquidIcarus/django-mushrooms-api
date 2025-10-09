from django.db import models

# Create your models here.

class Mushroom(models.Model):
    def __str__(self):
        return f'{self.common_name} - {self.scientific_name}'
    common_name = models.CharField(max_length=100, unique=True)
    scientific_name = models.CharField(max_length=100, unique=True)
    family = models.CharField(max_length=100, blank=True)
    genus = models.CharField(max_length=100, blank=True)
    cap_shape = models.CharField(max_length=50, blank=True)
    cap_color = models.CharField(max_length=50, blank=True)
    gill_attachment = models.CharField(max_length=50, blank=True)
    stem_color = models.CharField(max_length=50, blank=True)
    habitat = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    edibility = models.CharField(max_length=50, blank=True)
    image_url = models.URLField(blank=True)


