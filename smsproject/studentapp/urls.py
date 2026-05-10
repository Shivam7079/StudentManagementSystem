from django.urls import path

from . import views


urlpatterns = [

    # =========================
    # HOME PAGE
    # =========================

    path(
        '',
        views.home,
        name='home'
    ),

    # =========================
    # LOGIN PAGE
    # =========================

    path(
        'login/',
        views.login_page,
        name='login'
    ),

    # =========================
    # LOGOUT PAGE
    # =========================

    path(
        'logout/',
        views.logout_page,
        name='logout'
    ),

    # =========================
    # EDIT STUDENT
    # =========================

    path(
        'edit/<int:id>/',
        views.edit_student,
        name='edit_student'
    ),

    # =========================
    # DELETE STUDENT
    # =========================

    path(
        'delete/<int:id>/',
        views.delete_student,
        name='delete_student'
    ),

    # =========================
    # ATTENDANCE PAGE
    # =========================

    path(
        'attendance/',
        views.attendance,
        name='attendance'
    ),

    # =========================
    # REPORTS PAGE
    # =========================

    path(
        'reports/',
        views.reports,
        name='reports'
    ),

    # =========================
    # SETTINGS PAGE
    # =========================

    path(
        'settings/',
        views.settings_page,
        name='settings'
    ),

    # =========================
    # EXPORT EXCEL
    # =========================

    path(
        'export-excel/',
        views.export_students_excel,
        name='export_excel'
    ),

    # =========================
    # EXPORT PDF
    # =========================

    path(
        'export-pdf/',
        views.export_students_pdf,
        name='export_pdf'
    ),

    # =========================
    # REST API
    # =========================

    path(
        'api/students/',
        views.student_api,
        name='student_api'
    ),

    # =========================
    # AI CHATBOT
    # =========================

    path(
        'chatbot/',
        views.chatbot,
        name='chatbot'
    ),

    # =========================
    # STUDENT ID CARD
    # =========================

    path(
        'id-card/<int:id>/',
        views.generate_id_card,
        name='id_card'
    ),

]