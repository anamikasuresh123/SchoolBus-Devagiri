"""
URL configuration for schoolbus project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from schoolapp.views import *
from .import views

urlpatterns = [
    path('',Loginpage.as_view(),name='Loginpage'),
    path('busfair',Busfair.as_view(),name='busfair'),
    path('viewcomplaint',sendcomplaints.as_view(),name='viewcomplaint'),
    path('driverhome',driverhomepage.as_view(),name='driverhome'),
    path('assignedbus',assignedbus.as_view(),name='viewbusassigned'),
    path('studparent',viewstudentparent.as_view(),name='viewparentstudent'),
    path('parentstudent',addstudentparent.as_view(),name='addstudentparent'),  
    path('buses/', views.bus_list_view, name='bus_list'),
    path('buses/<int:bus_id>/students/', views.bus_students_view, name='bus_students'),
    path('busassign',busdetails.as_view(), name='driver_bus_details'),







    #########################################################################################


    path('viewstudents',Viewstudents.as_view(),name='viewstudents'),
    
    path('viewcomplaints',Viewcomplaint.as_view(),name='viewcomplaints'),
    path('sendreplay/<int:id>/', sendreplay.as_view(), name='sendreplay'),

    path('addbusfair',Addbusfair.as_view(),name='addbusfair'),
    path('addbusdetails',addbus.as_view(),name='addbusdetails'),
    path('viewbus',viewbus.as_view(),name='viewbus'),
    path('deletebus/<int:id>',deletebus.as_view(),name='deletebus'),

    path('viewbusfair',viewbusfair.as_view(),name='viewbusfair'),
    path('deletefair/<int:id>',deletefair.as_view(),name='deletefair'),
    path('ViewDriver',ViewDriver.as_view(),name='ViewDriver'),
    path('viewparents',Parent.as_view(),name='viewparents'),
    path('parent',AddParent.as_view(),name='parent'),

    path('delestudent',delestudent.as_view(),name='delestudent'),
    path('student',Student.as_view(),name='student'),
    path('Homepage',Homepage.as_view(),name='Homepage'),
    path('editstudent/<int:id>',EditStudent.as_view(),name='editstudent'),
    path('delestudent/<int:id>',delestudent.as_view()),

    path('adddriver',adddriver.as_view(),name='adddriver'),
    path('notification',notification.as_view(),name='notification'),
    path('route',addroute.as_view(),name='route'),
    # path('studentassign',addstudentassign.as_view(),name='studentassign'),
    path('viewrout',viewrout.as_view(),name='viewrout'),
    path('Accident',Accident.as_view(),name='accident'),
    path('alert',Alert.as_view(),name='alert'),
    path('attendence',attendence.as_view(),name='studentattendence'),
   







    path('loginapi',LoginPage_api.as_view()),
    path('parentapi',parentreg_api.as_view()),
    path('studentapi/<int:id>',StudentByLogin.as_view()),
    path('busfare/<int:id>',ParentBusFeeView.as_view()),
    path('status/<int:id>',ParentBusStatusAPI.as_view()),
    path('attendenceapi/<int:id>',ParentAttendanceAPI.as_view()),
    path('accidentapi',BusAccidentStatusAPI.as_view()),
    path('attendancest',attendancest.as_view()), 
    path('bus',bus_status.as_view()),

    
]
