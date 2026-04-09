
from django.db import models

class NewsTitle(models.Model):
    title = models.CharField("Title", max_length=50)
    description = models.CharField("Description", max_length=100)
    full_text = models.TextField("Full Text", blank=True)
    date = models.DateTimeField("Date")

    def __str__(self):
        return self.title
    class Meta:
        verbose_name = "News Title"
        verbose_name_plural = "News Titles"


# Create your models here.
