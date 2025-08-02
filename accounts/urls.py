from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RegisterView, 
    MyTokenObtainPairView, 
    ProfileView, 
    EmployeeViewSet,
    register_page,
    login_page,
    employee_page  # ✅ Make sure this is imported
)

router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', MyTokenObtainPairView.as_view(), name='login'),
    path('profile/', ProfileView.as_view(), name='profile'),

    # ✅ Frontend page routes
    path('register-page/', register_page, name='register-page'),
    path('login-page/', login_page, name='login-page'),
    path('employee-page/', employee_page, name='employee-page'),  # ✅ This line added

    # ✅ Employee API endpoints
    path('', include(router.urls)),
]