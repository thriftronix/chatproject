from django.db import models
from django.apps import AppConfig
from django.contrib.auth.models import User

class MyAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app'


class Contact(models.Model):
    user= models.ForeignKey(User, on_delete=models.CASCADE)
    phone= models.IntegerField()
    
    
class Room(models.Model):
    name = models.CharField(max_length=100, unique=True)
    created_at= models.DateTimeField(auto_now_add=True)
    created_by= models. ForeignKey(User, on_delete= models.CASCADE)
    
class Message(models.Model):
    room = models. ForeignKey(Room, on_delete=models.CASCADE)
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    text= models.TextField()
    timestamp= models.DecimalField(auto_noe_add=True)