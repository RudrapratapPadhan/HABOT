from django.shortcuts import render
from .models import Employee
from .serializers import EmployeeSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.core.paginator import Paginator

#get or post(get all create a new emp)
@api_view(['GET','POST'])
def employee_list_create(request):
    if request.method == 'POST':
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'GET':
        employee = Employee.objects.all()
        
        department = request.query_params.get('department')
        if department:
            employee = employee.filter(department=department)
        
        role = request.query_params.get('role')
        if role:
            employee = employee.filter(role=role)
        
        paginator = Paginator(employee,10) #show 10 employee per page.
        page_number = request.GET.get("page")
        page_obj = paginator.get_page(page_number)
            
        serializer = EmployeeSerializer(page_obj,many=True)
        return Response({
            "count":paginator.count,
            "total_pages":paginator.num_pages,
            "current_page":page_obj.number,
            "results":serializer.data
            },status=status.HTTP_200_OK)
        


#single employee detail
@api_view(['GET'])
def employee_detail(request,pk):
    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response({"error":"Employee not found"},status=status.HTTP_404_NOT_FOUND)
    
    serializer = EmployeeSerializer(employee)
    return Response(serializer.data,status=status.HTTP_200_OK)
        
        


@api_view(['PUT'])
def update_employee(request,pk):
    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response({"error":"Employee not found"},status=status.HTTP_404_NOT_FOUND)
    serializer = EmployeeSerializer(employee,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_employee(request,pk):
    try:
        employee = Employee.objects.get(pk=pk)
    except Employee.DoesNotExist:
        return Response({"error":"Employee not found"},status=status.HTTP_404_NOT_FOUND)
    employee.delete()
    return Response({"message":"Employee deleted"},status=status.HTTP_204_NO_CONTENT)



