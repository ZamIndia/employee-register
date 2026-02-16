from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee


def employee_list(request):
    selected_employee = None

    # CREATE OR UPDATE
    if request.method == "POST":

        # DELETE MODE
        if "delete_selected" in request.POST:
            ids = request.POST.getlist("selected_ids")
            if ids:
                Employee.objects.filter(id__in=ids).delete()
            return redirect("employee_list")

        # CREATE / UPDATE MODE
        emp_id = request.POST.get("emp_id")
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        emp_code = request.POST.get("emp_code")
        position = request.POST.get("position")

        if emp_id:  # UPDATE
            employee = get_object_or_404(Employee, id=emp_id)
            employee.name = name
            employee.mobile = mobile
            employee.emp_code = emp_code
            employee.position = position
            employee.save()
        else:  # CREATE
            Employee.objects.create(
                name=name,
                mobile=mobile,
                emp_code=emp_code,
                position=position
            )

        return redirect("employee_list")

    # FETCH FOR UPDATE
    if request.method == "GET" and request.GET.get("edit_id"):
        selected_employee = get_object_or_404(
            Employee,
            id=request.GET.get("edit_id")
        )

    employees = Employee.objects.all()

    return render(request, "employee/index.html", {
        "employees": employees,
        "selected_employee": selected_employee
    })