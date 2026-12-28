from django.contrib import admin
#import all the models that we created
from .models import Department, Employee, UserDetails, Project
from rest_framework.authtoken.models import Token


# Register your models here.
# so that we can manage the model and its data using the django's default admin website
admin.site.register(Department)
admin.site.register(Employee)
admin.site.register(UserDetails)
admin.site.register(Project)