from django.contrib.auth.models import User
from django.shortcuts import render  # ✅ For rendering HTML pages
from rest_framework import generics, permissions, viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Employee
from .serializers import (
    RegisterSerializer,
    MyTokenObtainPairSerializer,
    EmployeeSerializer
)

# ✅ Register API
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    def get(self, request, *args, **kwargs):
        return Response({"message": "Register API is working ✅"})

# ✅ JWT Login API
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer

# ✅ Profile API
class ProfileView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({'username': user.username, 'email': user.email})

# ✅ Employee CRUD API
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

# ✅ Frontend views
def register_page(request):
    return render(request, 'register.html')

def login_page(request):
    return render(request, 'login.html')

def employee_page(request):  # ✅ You missed this
    return render(request, 'employee.html')