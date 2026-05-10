from django.db import models


# STUDENT MODEL

class Student(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    course = models.CharField(max_length=100)

    mobile = models.CharField(max_length=15)

    photo = models.ImageField(
        upload_to='students/',
        null=True,
        blank=True
    )

    def __str__(self):

        return self.name


# ATTENDANCE MODEL

class Attendance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    date = models.DateField(auto_now_add=True)

    status = models.CharField(
        max_length=10,
        choices=(
            ('Present', 'Present'),
            ('Absent', 'Absent')
        )
    )

    def __str__(self):

        return self.student.name