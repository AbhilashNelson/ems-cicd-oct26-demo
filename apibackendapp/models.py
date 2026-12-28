from django.db import models
#import the django's built in User model so that we can add more fields
from django.contrib.auth.models import User

# Create your models here.

# create Department class by inheriting the 
# Model class in the models module
class Department(models.Model):
    #define the fields
    DepartmentId = models.AutoField(primary_key=True) #auto incr field
    DepartmentName = models.CharField(max_length=200) #string field
    #whenever we go to the admin UI of django
    #the dept name should be listed there when we click department
    #for that we are defining a special function
    def __str__(self):
        return self.DepartmentName

#The Employee Model
class Employee(models.Model):
    EmployeeId = models.AutoField(primary_key=True) 
    EmployeeName = models.CharField(max_length=200)
    Designation = models.CharField(max_length=200)
    Contact = models.CharField(max_length=200)
    DateOfJoining = models.DateField()
    DepartmentId = models.ForeignKey(Department,on_delete=models.CASCADE)
    IsActive = models.BooleanField(default=True)
    def __str__(self):
        return self.EmployeeName

#The UserDetails Model
class UserDetails(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, 
                                related_name='user_details')
    phoneno = models.CharField(max_length=20)
    email = models.EmailField()
    def __str__(self):
        return self.user.username

#The Project model - many to many relationship
class Project(models.Model):
    ProjectName = models.CharField(max_length=200, unique=True)
    Employees = models.ManyToManyField(Employee, related_name='projects')
    def __str__(self):
        return self.ProjectName
