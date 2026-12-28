#import the serializer module from rest_framework library
from rest_framework import serializers
#import all the models that we created
from .models import Employee,Department,UserDetails,Project
#import the built in User model of django
from django.contrib.auth.models import User

#create two functions for validation
from datetime import date
import re
#import the make_password function to hash the password
from django.contrib.auth.hashers import make_password

#function to validate if DateOfJoining is today's date
def date_of_joining_validation(dateOfJoining):
    #get today's date
    today = date.today()
    #if dateOfJoining is not today, then give an error
    if dateOfJoining != today:
        #gracefully giving an error back to the API request
        raise serializers.ValidationError("Date of joining must be today's date")
    return dateOfJoining

#function to validate name of employee. name should be at least 3 chars. only alphabets and space allowed
def emp_name_validation(employeeName):
    if len(employeeName) < 3 or not re.match("^[A-Za-z]+$", employeeName):
        raise serializers.ValidationError("Name must be at least 3 chars and contain only alphabets")
    return employeeName

#define all the serializers (to convert model instance to json and vice-versa)
#each serializer is a class which inherits ModelSerializer class of the module serializers

#define the searializer for creating api for the user to register
class SignupSerializer(serializers.ModelSerializer):
    #define and override the create() function to create a user
    def create(self, validated_data):
        #the validated data will contain the username and password sent by the user to register
        #we have to store the password as hashed password (encrypted password)
        validated_data["password"] = make_password(validated_data.get("password"))
        #create a user object (register a user) and then return that user
        user = super(SignupSerializer, self).create(validated_data)
        return user
    class Meta:
        model = User
        fields = ['username','password']

#define the login serializer
class LoginSerializer(serializers.ModelSerializer):
    #get the username and password from the user and send back the username only. not the password
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)
    #we are overiding the actual LoginSerializer of ModelSerialiser, thats why the fields need to be defined
    class Meta:
        model = User
        fields = ['username','password']

class DepartmentSerializer(serializers.ModelSerializer):
    #define another class for meta data
    class Meta: 
        #the Meta class will give the metadata (the fields to be included in the view's json output)
        #here we want all the fields from the model to be displayed in the view json
        model = Department
        fields = '__all__'

class EmployeeSerializer(serializers.ModelSerializer):
    Department = DepartmentSerializer(source='DepartmentId', read_only=True)
    #Get the Department details of the employee from the Department serializer
    #read_only=True means, the dept details will be listed only during a GET request
    #while doing a POST (to created / edit employee) just send only the DepartmentId (already in Employee model)

    #add validation functions if any
    #DateOfJoining = serializers.DateField(validators=[date_of_joining_validation])
    #EmployeeName = serializers.CharField(validators=[emp_name_validation], max_length=250)

    project_details = serializers.StringRelatedField(source='projects', many=True, read_only=True)
    #we are refering to the related_name='projects' in our Project model
    #many=True - this is a many to many field
    #read_only=True means, the project details will be listed only during a GET request

    class Meta: 
        model = Employee
        #fields = '__all__' will also work, but the order of fields may be weired
        fields = ('EmployeeId','EmployeeName','Designation','Contact','DateOfJoining',
                  'DepartmentId','IsActive','Department','project_details')

class UserDetailsSerializer(serializers.ModelSerializer):
    class Meta: 
        model = UserDetails
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta: 
        model = User #the built in User model imported
        fields = ('id','username') #we need only these two files to be listed

class ProjectSerializer(serializers.ModelSerializer):
    #we want a nested view, the list of employees for that project also inside the project details
    #get the details of employees from the EmployeeSerializer at first
    employee_details = EmployeeSerializer(source='Employees', required=False, many=True, read_only=True)
    #employee_details - used to get the details of employees in that proj during a project's GET request
    #source='Employees' - to pass the ids of employees in that proj as 'Employees' during POST/PUT/PATCH
    #required=False - some times we have to save/edit the project without saving the employee ids
    #many=True - to specify that it is a many-to-many relation
    #read_only=True - 'employee_details' is given back only during a get request. its not requed during POST

    class Meta: 
        model = Project
        #if you give __all__, the fields will be displaying only all the project fields (id and proj name)
        #but we want the employee details also, so we have to define all the custom fields as a tuple
        fields = ('id','ProjectName','Employees','employee_details')
        # all these fields will be displayed during a GET request
        # But during POST, no need to to send the 'employee_details' because its read_only True