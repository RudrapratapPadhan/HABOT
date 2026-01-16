from .import views
from django.urls import path

urlpatterns = [
    path('api/employees/',views.employee_list_create,name="employee-list-create"),
    path('api/employees/<int:pk>/',views.employee_detail,name="employee-detail"),
    path('api/employees/<int:pk>/update/',views.update_employee,name="update-employee"),
    path('api/employees/<int:pk>/delete/',views.delete_employee,name="delete-employee"),
    
]
