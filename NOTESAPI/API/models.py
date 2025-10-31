from django.db import models

class Notes(models.Model):

    title = models.CharField(max_length=50)
    content = models.CharField(max_length=300)
