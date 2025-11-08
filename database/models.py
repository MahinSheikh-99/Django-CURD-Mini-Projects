from django.db import models


# Create your models here.
class Staff(models.Model):
	sname=models.CharField(max_length=30)
	sadd=models.CharField(max_length=30)
	suserid=models.CharField(max_length=30)
	spass=models.IntegerField()
	simg=models.FileField(upload_to='uplode/',max_length=250,null=True,default=None)