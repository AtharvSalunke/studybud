from pyexpat import model
from django.db import models

# Create your models here.


class room(modes.Model):
    # hsot = 
    # topic = 
    name = models.CharField(max_length = 200)
    description = models.TextField(null = True, blank = True)
    #participants = 
    updated = models.DateTimeField(auto_now = True)
    created = models.DateTimeField(auto_now_add = True)    # this takes the snapshot

    def __str__(self):
        return self.name
