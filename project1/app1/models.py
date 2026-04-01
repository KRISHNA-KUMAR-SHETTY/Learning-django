from django.db import models

# Create your models here.
# class Employee(models.)
class Employee(models.Model):
    empid= models.IntegerField(primary_key=True)
    ename= models.CharField(max_length=50)
    job= models.CharField(max_length=50)
    sal= models.IntegerField()
    comm= models.IntegerField(null=True)

    def __str__(self):
        return f"{self.empid}  {self.ename} {self.job}"
