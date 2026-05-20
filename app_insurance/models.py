from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.models import User
# Create your models here.


class CustomUser(AbstractUser):
    user_type=models.CharField(max_length=255,default=1)
    status=models.IntegerField(default=0)

    def __str__(self):
       return self.username
    
class Agent(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    department=models.CharField(max_length=255)
    mobile_number=models.CharField(max_length=255)
    profile_image=models.ImageField(upload_to='profile_photos/')

    def __str__(self):
        return self.user.username

class Client(models.Model):
    campaign = models.ForeignKey('Campaign',on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=10,unique=True)
    address = models.TextField(null=True,blank=True)
    profile_image = models.ImageField(upload_to='client_profiles/',null=True,blank=True)
    income = models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    childrens = models.IntegerField( null=True,blank=True)
    any_insurance = models.CharField(max_length=100,null=True,blank=True)
    adharnumber = models.CharField(max_length=12,unique=True,null=True,blank=True)
    pancard = models.CharField(max_length=10,unique=True,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Campaign(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    campaignname = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    place = models.CharField(max_length=100)
    image = models.ImageField(upload_to='campaign/')