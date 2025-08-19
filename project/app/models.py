from django.db import models

# Create your models here.

class Student(models.Model):
    name =models.CharField(max_length=50)
    email =models.EmailField()
    contact =models.IntegerField()
    image =models.ImageField(upload_to='image/')
    resume =models.FileField(upload_to='file/') 


# class Student(models.Model):
#     name = models.CharField(max_length=50)
#     email = models.EmailField()
#     document = models.FileField(upload_to='file/')
#     image=models.ImageField(upload_to='image/')
#     vedioo=models.FileField(upload_to='video/',null=True, blank=True)
#     passw= models.CharField(max_length=50)
#     c_passw =models.CharField(max_length=50)