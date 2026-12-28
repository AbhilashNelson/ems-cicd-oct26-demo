from rest_framework.test import APITestCase, APIClient
from .models import Employee,Department,Project
from .serializers import EmployeeSerializer
from datetime import date
from django.urls import reverse
from rest_framework import status

# Create your tests here.

#Create the EmployeeViewSetTest class by inheriting the APITestCase class
class EmployeeViewSetTest(APITestCase):
    #define a setUp() function to initalize an instance of an employee
    def setUp(self):
        #create a sample department object to supply while employee instance is created
        self.department = Department.objects.create(DepartmentName="HR") 
        #create few sample projects too for the employee instance
        self.project1 = Project.objects.create(ProjectName="CMS Web App")
        self.project2 = Project.objects.create(ProjectName="CMS Mobile App")
        #now we can proceed with creating the employee instance 
        #this is a common employee instance for all the tests
        self.employee = Employee.objects.create(
            EmployeeName = "Jackie Chan",
            Designation = "Kungfu Master",
            Contact = "China Main Land",
            DateOfJoining = date(2026, 12, 21),
            DepartmentId = self.department,
            IsActive = True
        )
        #now assign the projects for the employee 
        self.employee.projects.set([self.project1, self.project2])
        #create an object of APIClient class
        self.client = APIClient()

    #Define our Test Case 1: Check Listing Employees 
    def test_employee_list(self):
        #use reverse() fn to automatically get the employee list api url 
        #/api/employees

        #response from the test sample - SET A (using the test's list mechanism)
        url = reverse("employee-list")
        #get the response by sending a GET request to the url using the APIclient obj
        response = self.client.get(url)
        #now we will have the response, compare that with the other one

        #response from the test sample - SET B (using our actual code in the project)
        #get the test sample list of employees
        employees = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)

        #Compare the responses from the SET A with SET B using assertEqual() function
        #output of the 'response' should be compared with the output of the 'serializer'
        self.assertEqual(response.data, serializer.data) #check if data format is same
        #also compare the status code of the request (should be 200 OK)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    #Define our Test Case 2: Check Get an Employee Details 
    def test_employee_details(self):
        #will be testing /api/employees/3/ , eg: to get the details of employee with id 3
        #here we have to fetch the id of the employee that we created 'Jackie Chan'
        url = reverse("employee-detail", args=[self.employee.EmployeeId]) #change 1
        response = self.client.get(url)
        serializer = EmployeeSerializer(self.employee) #change 2
        self.assertEqual(response.data, serializer.data) 
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        #Define our Test Case 3: Check Get an Employee using search
    def test_employee_search(self):
        #while listing, in view, we mentioned that employee can be searched using EmployeeName,Designation
        url = reverse("employee-list")+'?search=Jackie'
        response = self.client.get(url)
        #here we are not checking if testing response and serializer response is the same
        #so we need only the testing response
        #we are checking if we can get at least one result by using the search=Jackie
        #and also check if the result 'EmployeeName' contains 'Jackie'
        self.assertEqual(response.status_code, status.HTTP_200_OK) #test 1 for status code
        for employee in response.data:
            self.assertIn("Jackie", employee['EmployeeName'])
            #test2, from the result check if the EmployeeName field contains the value 'Jackie'

    #Define our Test Case 4: Delete the Employee 
    def test_employee_delete(self):
        #will be testing /api/employees/3/ , eg: to delete the employee with id 3
        url = reverse("employee-detail", args=[self.employee.EmployeeId])
        response = self.client.delete(url) #use DELETE request
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    #Define our Test Case 5: Add an Employee 
    def test_employee_create(self):
        url = reverse("employee-list")
        data = {
        "EmployeeName": "Bruce Lee",
        "Designation": "Martial Art Trainer",
        "Contact": "45789526",
        "DateOfJoining": "2026-12-15",
        "DepartmentId": self.department.DepartmentId,
        "IsActive": True,
        "projects":[self.project1.id, self.project2.id]
        }
        response = self.client.post(url, data, format='json') #send the emp details as POST request
        self.assertEqual(response.status_code, status.HTTP_201_CREATED) #check if data inserted successfully