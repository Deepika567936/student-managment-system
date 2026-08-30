from django.db import models
from django.contrib.auth.models import User
class Department(models.Model):
   name = models.CharField(max_length=100)
   def __str__(self):
      return self.name
class Student3(models.Model):
   name =  models.CharField(max_length = 100)
   math = models.FloatField()
   science = models.FloatField()
   english = models.FloatField()
   user = models.ForeignKey(User,on_delete=models.CASCADE,blank=True,null=True)
   department = models.ForeignKey(Department,on_delete=models.CASCADE,blank=True,null=True)
   profile = models.ImageField(upload_to='student/', default='student/ji.jpg',null=True,blank=True)
   def grade_points(self,marks):
      if marks >= 90:
         return 4
      elif marks >= 75:
         return 3
      elif marks >=40:
         return 2
      else:
         return 0
   def gpa(self):
      math_grade = self.grade_points(self.math)
      science_grade = self.grade_points(self.science)
      english_grade = self.grade_points(self.english)
      total_points = (math_grade*4)+(science_grade*3)+(english_grade*2)
      credit = 4+3+2
      gpa = round(total_points/credit,2)
      return gpa
   def total(self):
      return self.math + self.science + self.english
   def grade(self):
     gp =  self.gpa()
     if gp >=4.0:
        return 'A'
     elif gp>=3.5:
        return 'B'
     elif gp>=2.5:
        return 'C'
     else:
        return 'Fail'
   def status(self):
      return "Pass" if self.gpa()>=2.5 else 'Fail'
class Profile_Model(models.Model):
   user = models.OneToOneField(User,on_delete=models.CASCADE)
   image = models.ImageField(upload_to= 'student/', default='profile.jpg')
   def __str__(self):
      self.user.username

      

# Create your models here.
