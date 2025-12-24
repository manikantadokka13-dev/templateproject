from django.db import models

# Create your models here.
class Student(models.Model):
    std_id=models.IntegerField()
    std_name=models.CharField(max_length=150)
    std_age=models.IntegerField()
    GENDER_CHOICES=[
        ('M','male'),
        ('f','Female')
    ]
    stu_gender=models.CharField(max_length=1 ,choices=GENDER_CHOICES)

