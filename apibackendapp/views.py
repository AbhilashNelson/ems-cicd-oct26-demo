from .models import Department,Employee,UserDetails,User,Project
from .serializers import DepartmentSerializer, EmployeeSerializer, UserDetailsSerializer,UserSerializer,ProjectSerializer
from rest_framework import viewsets, filters
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .serializers import SignupSerializer, LoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate

# Create your views here.

#since Signup View requires heavy customization, we choose to use the APIView class 
class SignupAPIView(APIView):
    permission_classes = [AllowAny] #can use [] or AllowAny(recommended) for public access
    #since its APIView class, we have to custom define the post() function for POST request
    def post(self,request): 
        #accepting two parameters- the self instance object of the class
        #and also the request object which contains the username and password send by the user
        #fetch the serializer and create an object
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            #if validation of username and password is success, the proceed with creating the user
            user = serializer.save()
            #once the user is created, create the JWT token(s) for the user
            refresh = RefreshToken.for_user(user)
            #now the user is created, token is generated, we can send a response back to the user
            return Response({
                "user_id":user.id,
                "username":user.username,
                "access":str(refresh.access_token),
                "refresh":str(refresh),
                },status=status.HTTP_201_CREATED)
        else:
            #if the provided data by the user is not valid, we have to send a bad request status
            return Response({
                            "status":status.HTTP_400_BAD_REQUEST,
                            "data":serializer.errors
                            },status=status.HTTP_400_BAD_REQUEST)


#since login View requires heavy customization, we choose to use the APIView class 
class LoginAPIView(APIView):
    permission_classes = [AllowAny] #can use [] or AllowAny(recommended) for public access
    #since its APIView class, we have to custom define the post() function for POST request
    def post(self,request): 
        #accepting two parameters- the self instance object of the class
        #and also the request object which contains the username and password send by the user
        #fetch the serializer and create an object
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            #if the serializer is valid, then fetch the username and password from the validated data
            #so that we can use both for checking the authentication
            username = serializer.validated_data["username"]
            password = serializer.validated_data["password"]
            #now we can proceed with authenticating the user
            user = authenticate(request,username=username,password=password)
            #if the user is not none, that means the auth was succesful
            if user is not None:
                #get the JWT token for the user
                refresh = RefreshToken.for_user(user)
                #now the user is created, token is generated, we can send a response back to the user
                return Response({
                    "status":status.HTTP_200_OK,
                    "username":user.username,
                    "access":str(refresh.access_token),
                    "refresh":str(refresh),
                    "message":"success"
                    },status=status.HTTP_200_OK)
            else:
                #if the username or password is not valid
                return Response({
                    "status":status.HTTP_401_UNAUTHORIZED,
                    "message":"Why take the pain?? its wrong!! Invalid username or password"
                    },status=status.HTTP_401_UNAUTHORIZED)
        else:
            #if the provided data by the user is not valid, we have to send a bad request status
            return Response({
                            "status":status.HTTP_400_BAD_REQUEST,
                            "data":serializer.errors
                            },status=status.HTTP_400_BAD_REQUEST)



# create DepartmentViewSet class by inheriting the ModelViewSet class of 
# the viewsets module
class DepartmentViewSet(viewsets.ModelViewSet):
    # define a queryset to get all the objects (eg: departments) from Department Model
    # (or simply, get all the department rows from the Department Table)
    queryset = Department.objects.all()
    # also define an object of the Department Serializer class
    serializer_class = DepartmentSerializer
    permission_classes = []

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filter_backends = [filters.SearchFilter] #create a filter_backends object of the SearchFilter class
    search_fields = ['EmployeeName','Designation'] #enable employee search using these fields
    permission_classes = [] #just opened without authentication for testing
    

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserDetailsViewSet(viewsets.ModelViewSet):
    queryset = UserDetails.objects.all()
    serializer_class = UserDetailsSerializer

class ProjectsViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer