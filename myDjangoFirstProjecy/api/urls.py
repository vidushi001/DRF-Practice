from django.contrib import admin
from django.urls import path
from DjangoRestApi import views
from DRFApi.views import getemployes,create_emp,emplopee,register,login

urlpatterns = [
    path('getStudents/', views.getStudents, name='getStudents'),
    path('getStudentsFromDatabase/', views.getStudentsFromDatabase, name='getStudentsFromDatabase'),
    path('createStudent/', views.createStudent, name='createStudent'),
    path('StudentAPIView/', views.StudentAPIView.as_view(), name='StudentAPIView'),
    path('registerUser/',views.registerUser.as_view(), name='registerUser'),
    path('getEmployes/',getemployes,name='getEmpsList'),
    path('createEmp/',create_emp,name='create_emp'),
    path('emplopee/',emplopee.as_view()),
    path('emplopee/<int:pk>/',emplopee.as_view()),
    path('register/',register.as_view()),
    path('login/',login.as_view())
    # path('getStudents/<int:id>/', views.getStudents, name='getStudentDetails'),
]