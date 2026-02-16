from django.contrib import admin
from django.urls import path
from employee import views

urlpatterns = [
    path("", views.employee_list, name="employee_list"),
    path("admin/", admin.site.urls),
]
