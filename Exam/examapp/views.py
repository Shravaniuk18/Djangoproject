from django.shortcuts import render, redirect,get_object_or_404
from .models import  Student, Question, TestResult, Subject
from django.http import HttpResponse
from django.utils import timezone


# ---------- AUTH ----------

def getloginpage(request):
    return render(request, 'login.html')

def getragisterpage(request):
    return render(request, 'student/register.html')

def registerstudent(request):
    if request.method == "POST":
        Student.objects.create(
            sname=request.POST['name'],
            semail=request.POST['email'],
            smob_no=request.POST['mobile']
        )
        return redirect('login')

def loginstudent(request):
    email = request.POST['email']
    student = Student.objects.filter(semail=email)
    if student:
        return render(request, 'subject.html')
    return redirect('login')


# ---------- STUDENT CRUD ----------
def showallstudent(request):
    students = Student.objects.all()
    return render(request, 'student/showallstudent.html', {'students': students})

def getStudentcurd(request):
    return render(request, 'student/addstudent.html')

def updatestudent(request, id):
    student = Student.objects.get(sid=id)
    if request.method == "POST":
        student.sname = request.POST['name']
        student.semail = request.POST['email']
        student.smob_no = request.POST['mobile']
        student.save()
        return redirect('/students/')
    return render(request, 'student/updatestudent.html', {'student': student})

def deletestudent(request, id):
    student = Student.objects.get(sid=id)
    student.delete()
    return redirect('/students/')


def addquestion(request):
    if request.method == "POST":
        Question.objects.create(
            qno=request.POST['qno'],
            qname=request.POST['qname'],
            op1=request.POST['op1'],
            op2=request.POST['op2'],
            op3=request.POST['op3'],
            op4=request.POST['op4'],
            corr_ans=request.POST['corr_ans'],
            subject=request.POST['subject']
        )
        return redirect('/questions/')
    return render(request, 'questions/addquestion.html')
    
def showallquestion(request):
    questions = Question.objects.all()
    return render(request, 'questions/showallquestion.html', {'questions': questions})

def start_test(request, subject):
    subject_obj = get_object_or_404(Subject, name=subject)
    questions = Question.objects.filter(subject=subject_obj)

    duration = subject_obj.duration  # in minutes

    context = {
        'subject': subject_obj,
        'questions': questions,
        'duration': duration,
    }

    return render(request, 'starttest.html', context)