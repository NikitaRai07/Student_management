from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import DepartmentForm, EmployeeForm

# 1. Display List of Employees
def employee_list(request):
    employees = Employee.objects.select_related('department').all()
    return render(request, 'company/employee_list.html', {'employees': employees})

# 2. Detailed Record of an Employee
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'company/employee_detail.html', {'employee': employee})

# 3. Add Department
def add_department(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_employee') # Redirect to add employee after creating dept
    else:
        form = DepartmentForm()
    return render(request, 'company/form.html', {'form': form, 'title': 'Add Department'})

# 4. Add Employee
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'company/form.html', {'form': form, 'title': 'Add Employee'})
