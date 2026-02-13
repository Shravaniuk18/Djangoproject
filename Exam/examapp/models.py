from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    duration = models.IntegerField(help_text="Duration in minutes")

    def __str__(self):
        return self.name


class Question(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    question_text = models.TextField()

    option1 = models.CharField(max_length=255)
    option2 = models.CharField(max_length=255)
    option3 = models.CharField(max_length=255)
    option4 = models.CharField(max_length=255)

    correct_answer = models.CharField(max_length=255)
    level = models.CharField(
        max_length=20,
        choices=[
            ('easy', 'Easy'),
            ('medium', 'Medium'),
            ('exam', 'Exam Level')
        ]
    )

    def __str__(self):
        return self.question_text[:50]


class Student(models.Model):
    sname = models.CharField(max_length=100)
    semail = models.EmailField(unique=True)
    smob_no = models.BigIntegerField()

    def __str__(self):
        return self.sname

class Question(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    qname = models.CharField(max_length=255)
    op1 = models.CharField(max_length=100)
    op2 = models.CharField(max_length=100)
    op3 = models.CharField(max_length=100)
    op4 = models.CharField(max_length=100)
    corr_ans = models.CharField(max_length=100)
    level = models.CharField(max_length=20)

    def __str__(self):
        return self.qname

class TestResult(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.IntegerField()
    total_marks = models.IntegerField()
    submitted_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.subject}"
