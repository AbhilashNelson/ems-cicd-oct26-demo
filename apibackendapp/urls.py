#import all the required classes and the view(s) that we created
from rest_framework.routers import DefaultRouter
from . import views
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

#Define an object 'router' of the DefaultRouter class
router = DefaultRouter()

#just a comment
#now we register all the views to its corresponding end points that we give
router.register(r'departments',views.DepartmentViewSet) #r for considering the text as 'raw text'
router.register(r'employees',views.EmployeeViewSet)
router.register(r'users',views.UserViewSet)
router.register(r'userdetails',views.UserDetailsViewSet)
router.register(r'projects',views.ProjectsViewSet)

#since our signup and login as APIViews, we have to add it directly to the urlpatterns list
urlpatterns = [
    path("signup/",views.SignupAPIView.as_view(),name="user-signup"),
    path("login/",views.LoginAPIView.as_view(),name="user-login"),
    path("token/refresh/",TokenRefreshView.as_view(),name="token_refresh"),
]

#to the created 'urlpatterns' list, append our existing router urls also
urlpatterns = urlpatterns + router.urls