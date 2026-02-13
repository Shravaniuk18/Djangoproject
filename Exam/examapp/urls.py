from django.urls import path
from . import views

urlpatterns = [
    path('', views.getloginpage, name='login'),
    path('register/', views.getragisterpage, name='register'),
    path('registerstudent/', views.registerstudent),
    path('loginstudent/', views.loginstudent),
    path('questions/add/', views.addquestion, name='addquestion'),
    path('questions/', views.showallquestion, name='showallquestion'),
    path('students/', views.showallstudent),
    path('student/add/', views.getStudentcurd),
    path('student/update/<int:id>/', views.updatestudent),
    path('student/delete/<int:id>/', views.deletestudent),
    path('starttest/<str:subject>/', views.start_test, name='start_test')

]
