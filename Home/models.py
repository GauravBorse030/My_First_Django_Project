from django.db import models

# Create your models here.
class Book(models.Model):
    full_name= models.CharField(max_length=100)
    mobile_No= models.CharField(max_length=10)
    email= models.CharField(max_length=100)
    person= models.IntegerField()
    date= models.DateField()

    def __str__(self):
        return self.name

class LogIn(models.Model):
    email_id= models.CharField(max_length=100)
    password= models.CharField(max_length=100)
    date= models.DateField()


class SignUp(models.Model):
    full_name= models.CharField(max_length=100)
    email= models.CharField(max_length=100)
    password= models.CharField(max_length=100)
    date= models.DateField()
