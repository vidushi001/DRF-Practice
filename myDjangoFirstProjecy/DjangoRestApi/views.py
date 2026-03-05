
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from .models import Student
from django.contrib.auth.models import User
from .serializer import StudentSerializer,UserSerializer

# Create your views here.
@api_view(['GET','POST','DELETE','PUT'])
def getStudents(request):
    students = [{'id': 1, 'name': 'John', 'age': 20}, {'id': 2, 'name': 'Jane', 'age': 21}, {'id': 3, 'name': 'Jim', 'age': 22}]
    if request.method == 'GET':
        id = request.GET.get('id')
        if id:
            # GET ID BASED DATA FROM STUDENTS LIST
            student = next((s for s in students if str(s['id']) == str(id)), None)
            print("student",student)
            return Response({'message': 'GET request received', 'data': student})
        else:
            return Response({'message': 'GET request received', 'data': students})
    elif request.method == 'POST':
        data = request.data
        print("data",data)
        students.append(data)
        return Response({'message': 'POST request received', 'data': students})
    elif request.method == 'DELETE':
        id = request.GET.get('id')
        if id:
            # DELETE ID BASED DATA FROM STUDENTS LIST
            students = [s for s in students if str(s['id']) != str(id)]
            return Response({'message': 'DELETE request received', 'data': students})
        else:
            return Response({'message': 'DELETE request received', 'data': students})
    elif request.method == 'PUT':
        id = request.data.get('id')
        name = request.data.get('name')
        age = request.data.get('age')
        if id:
            # UPDATE ID BASED DATA FROM STUDENTS LIST
            student = [s for s in students if str(s['id']) == str(id)][0]
            student['name'] = name
            student['age'] = age
            return Response({'message': 'PUT request received', 'data': students})
        else:
            return Response({'message': 'PUT request received', 'data': students})

@api_view(['GET'])
def getStudentsFromDatabase(request):
    students = Student.objects.all()
    serializer = StudentSerializer(students, many=True) # many=True to serialize multiple objects
    return Response({'message': 'GET request received', 'data': serializer.data})

@api_view(['POST'])
def createStudent(request):
    data = request.data
    print("data",data)
    serializer = StudentSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'POST request received', 'data': serializer.data})
    else:
        print("serializer.errors",serializer.errors)
        return Response({'message': 'POST request received', 'data': serializer.errors})

class StudentAPIView(APIView):
    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response({'message': 'GET request received by class based view', 'data': serializer.data})
    def post(self, request):
        data = request.data
        print("data",data)
        serializer = StudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'POST request received by class based view', 'data': serializer.data})
        else:
            return Response({'message': 'POST request received by class based view', 'data': serializer.errors})

class registerUser(APIView):
    def post(self,request):
        data = request.data
        print("data",data)
        userSerializer = UserSerializer(data=data)
        if userSerializer.is_valid():
            user = userSerializer.save()
            return Response({'message': 'User registered successfully', 'data': user.username})
        else:
            return Response({'message': 'User registration failed', 'data': userSerializer.errors})
