from django.shortcuts import render, redirect
from .models import Student, Attendance
from .forms import StudentForm, AttendanceForm

from django.core.paginator import Paginator
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponse, JsonResponse

from django.core.mail import send_mail

from rest_framework.response import Response
from rest_framework.decorators import api_view

from .serializers import StudentSerializer

import openpyxl
from reportlab.pdfgen import canvas
import json


# =========================
# LOGIN PAGE
# =========================

def login_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

        else:

            messages.error(
                request,
                'Invalid Username or Password'
            )

    return render(
        request,
        'login.html'
    )


# =========================
# LOGOUT PAGE
# =========================

def logout_page(request):

    logout(request)

    return redirect('/login/')


# =========================
# EMAIL FUNCTION
# =========================

def send_student_email(student):

    send_mail(

        subject='Student Added Successfully',

        message=(
            f'{student.name} has been '
            f'added successfully.'
        ),

        from_email='your_email@gmail.com',

        recipient_list=[student.email],

        fail_silently=True

    )


# =========================
# HOME PAGE
# =========================

@login_required(login_url='/login/')
def home(request):

    search = request.GET.get('search')

    students = Student.objects.all()

    # SEARCH

    if search:

        students = students.filter(
            name__icontains=search
        )

    # TOTAL STUDENTS

    total_students = students.count()

    # PAGINATION

    paginator = Paginator(
        students,
        5
    )

    page_number = request.GET.get('page')

    students = paginator.get_page(
        page_number
    )

    # FORM

    form = StudentForm()

    # SAVE STUDENT

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            # EMAIL SEND

            send_student_email(
                form.instance
            )

            return redirect('/')

    # =========================
    # COURSE ANALYTICS
    # =========================

    course_data = Student.objects.values(
        'course'
    ).annotate(
        total=Count('course')
    )

    courses = []
    course_counts = []

    for data in course_data:

        courses.append(
            data['course']
        )

        course_counts.append(
            data['total']
        )

    # =========================
    # ATTENDANCE ANALYTICS
    # =========================

    present_count = Attendance.objects.filter(
        status='Present'
    ).count()

    absent_count = Attendance.objects.filter(
        status='Absent'
    ).count()

    context = {

        'students': students,

        'form': form,

        'total_students': total_students,

        'courses': json.dumps(courses),

        'course_counts': json.dumps(course_counts),

        'present_count': present_count,

        'absent_count': absent_count

    }

    return render(
        request,
        'home.html',
        context
    )


# =========================
# DELETE STUDENT
# =========================

@login_required(login_url='/login/')
def delete_student(request, id):

    student = Student.objects.get(
        id=id
    )

    student.delete()

    return redirect('/')


# =========================
# EDIT STUDENT
# =========================

@login_required(login_url='/login/')
def edit_student(request, id):

    student = Student.objects.get(
        id=id
    )

    if request.method == 'POST':

        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect('/')

    else:

        form = StudentForm(
            instance=student
        )

    context = {

        'form': form

    }

    return render(
        request,
        'edit.html',
        context
    )


# =========================
# ATTENDANCE PAGE
# =========================

@login_required(login_url='/login/')
def attendance(request):

    attendance_data = Attendance.objects.all()

    form = AttendanceForm()

    if request.method == 'POST':

        form = AttendanceForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect('/attendance/')

    context = {

        'attendance_data': attendance_data,

        'form': form

    }

    return render(
        request,
        'attendance.html',
        context
    )


# =========================
# REPORT PAGE
# =========================

@login_required(login_url='/login/')
def reports(request):

    return render(
        request,
        'reports.html'
    )


# =========================
# SETTINGS PAGE
# =========================

@login_required(login_url='/login/')
def settings_page(request):

    return render(
        request,
        'settings.html'
    )


# =========================
# EXPORT EXCEL
# =========================

@login_required(login_url='/login/')
def export_students_excel(request):

    workbook = openpyxl.Workbook()

    worksheet = workbook.active

    worksheet.title = 'Students'

    headers = [

        'Name',
        'Email',
        'Course',
        'Mobile'

    ]

    worksheet.append(headers)

    students = Student.objects.all()

    for student in students:

        worksheet.append([

            student.name,
            student.email,
            student.course,
            student.mobile

        ])

    response = HttpResponse(
        content_type='application/ms-excel'
    )

    response['Content-Disposition'] = (
        'attachment; filename=students.xlsx'
    )

    workbook.save(response)

    return response


# =========================
# EXPORT PDF
# =========================

@login_required(login_url='/login/')
def export_students_pdf(request):

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        'attachment; filename=students.pdf'
    )

    pdf = canvas.Canvas(response)

    pdf.setFont(
        "Helvetica-Bold",
        16
    )

    pdf.drawString(
        200,
        800,
        "Student Report"
    )

    students = Student.objects.all()

    y = 750

    pdf.setFont(
        "Helvetica",
        12
    )

    for student in students:

        text = (

            f"{student.name} | "
            f"{student.email} | "
            f"{student.course} | "
            f"{student.mobile}"

        )

        pdf.drawString(
            50,
            y,
            text
        )

        y -= 30

    pdf.save()

    return response


# =========================
# STUDENT ID CARD
# =========================

@login_required(login_url='/login/')
def generate_id_card(request, id):

    student = Student.objects.get(
        id=id
    )

    response = HttpResponse(
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename={student.name}_id.pdf'
    )

    p = canvas.Canvas(response)

    p.setFont(
        "Helvetica-Bold",
        20
    )

    p.drawString(
        180,
        800,
        "STUDENT ID CARD"
    )

    p.setFont(
        "Helvetica",
        14
    )

    p.drawString(
        100,
        740,
        f"Name: {student.name}"
    )

    p.drawString(
        100,
        710,
        f"Email: {student.email}"
    )

    p.drawString(
        100,
        680,
        f"Course: {student.course}"
    )

    p.drawString(
        100,
        650,
        f"Mobile: {student.mobile}"
    )

    p.save()

    return response


# =========================
# AI CHATBOT
# =========================

def chatbot(request):

    if request.method == "POST":

        msg = request.POST.get(
            "message"
        ).lower()

        # STUDENT

        if "student" in msg:

            reply = (
                "You can add, edit "
                "and manage students."
            )

        # ATTENDANCE

        elif "attendance" in msg:

            reply = (
                "Open Attendance section "
                "to manage attendance."
            )

        # REPORTS

        elif "report" in msg:

            reply = (
                "Reports are available "
                "in reports section."
            )

        # LOGIN

        elif "login" in msg:

            reply = (
                "Use username and password "
                "to login."
            )

        # PDF

        elif "pdf" in msg:

            reply = (
                "PDF report can be "
                "downloaded from reports."
            )

        # EXCEL

        elif "excel" in msg:

            reply = (
                "Excel report available "
                "in reports section."
            )

        # DEFAULT

        else:

            reply = (
                "Hello 👋 I am your "
                "Student Assistant Bot."
            )

        return JsonResponse({

            "reply": reply

        })

    return JsonResponse({

        "reply": "Invalid Request"

    })


# =========================
# REST API
# =========================

@api_view(['GET'])
def student_api(request):

    students = Student.objects.all()

    serializer = StudentSerializer(
        students,
        many=True
    )

    return Response(
        serializer.data
    )