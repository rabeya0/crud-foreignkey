from django.db import models
from event.models import *
from django.contrib.auth.models import AbstractUser

class EventUserModel(AbstractUser):
    USER_TYPE=[
        ('admin','admin'),
        ('creator','creator'),
    ]

    user_type=models.CharField(choices=USER_TYPE,max_length=100,null=True)
    profile_image=models.ImageField(upload_to='img',null=True)
    full_name=models.CharField(max_length=100,null=True)

    def __str__(self):
        return self.username
    
class  CategoryModel (models.Model):
    category_name=models.CharField(max_length=100,null=True)

    def __str__(self):
        return f'{self.category_name}'


class EventModel(models.Model):
    STATUS=[
        ('NotStarted','NotStarted'),
        ('InProgress','InProgress'),
        ('Completed','Completed'),

    ]
    event_title=models.CharField(max_length=100 ,null=True)
    category=models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    description=models.TextField(null=True)
    event_date=models.DateField(null=True)
    status=models.CharField(max_length=100, null=True, choices=STATUS)
    created_by=models.ForeignKey(EventUserModel, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.event_title
