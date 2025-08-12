from django.db import models

# Create your models here.

# class login(models.Model):
#     name = models.CharField(max_length=100)
#     contact = models.IntegerField()
#     email = models.EmailField(max_length=50)


# def __str__():


class Login (models.Model):
    name = models.CharField(max_length=100)
    contact = models.IntegerField()
    email = models.EmailField(max_length=50)

    def __str__(self):
        return __name__
    


class Employee (models.Model):
    Employee_name = models.CharField(max_length=100)
    Contact = models.IntegerField()
    Email = models.EmailField(max_length=50)
    Salary = models.BigIntegerField()
    Qualification = models.CharField(max_length=100)

    def __str__(self):
        return __name__