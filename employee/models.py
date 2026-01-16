from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    
    
    class DepartmentChoices(models.TextChoices):
        HR = "HR","HR"
        ENGINEERING = "ENG","Engineering"
        SALES = "SALES","Sales"
    department = models.CharField(max_length = 10,choices=DepartmentChoices.choices,blank=True)
    
    class RoleChoices(models.TextChoices):
        MANAGER = "MANAGER","Manager"
        DEVELOPER = "DEVELOPER","Developer"
        ANALYST = "ANALYST","Analyst"
        
    role = models.CharField(max_length=20,blank=True,choices=RoleChoices.choices)
    date_joined = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} works on {self.department}"
    
   
