from datetime import timezone
import json
from urllib import request
from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from .serializer import *

from .forms import *

from .models import *

# Create your views here.
class Loginpage(View):
    def get(self,request):
        return render(request,'school/loginpage.html')
    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')
        try:
            obj=logintable.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
            if obj.usertype=='driver':
                return HttpResponse('''<script>alert("login succesfull");window.location='/driverhome'</script>''')
            elif obj.usertype=='admin':
                return HttpResponse('''<script>alert("login succesfull");window.location='/Homepage'</script>''')
            else :
                return HttpResponse('''<script>alert("invalid user");window.location='/'</script>''')
            
        except logintable.DoesNotExist:
                return HttpResponse('''<script>alert("invalid credentials");window.location='/Homepage'</script>''')

class Busfair(View):
    def get(self,request):
        return render(request,'driver/busfair.html')    
    
class sendcomplaints(View):
    def get(self,request):

        return render(request,'parent/viewcomplaint.html')   
    

class Viewstudent(View):
    def get(self,request):
        obj=studenttable.objects.all()
        return render(request,'parent/viewstudent.html',{'student':obj})   
    
class driverhomepage(View):
    def get(self,request):
        return render(request,'driver/driverhome.html')  
    
class Homepage(View):
    def get(self,request):
        return render(request,'school/adminhomepage.html')



    
class Viewcomplaint(View):
    def get(self,request):
        c=complaintTable.objects.all()
        return render(request,'school/viewcomplaints.html',{'complaint':c})
class sendreplay(View):
    def post(self, request, id):
        obj = complaintTable.objects.get(id=id)
        reply_text = request.POST.get('reply')
        obj.reply = reply_text
        obj.save()
        return HttpResponse( '''<script>alert("Reply Sent");window.location='/viewcomplaints'</script>''' )


    
    
    

class viewbusfair(View):
    def get(self,request):
     obj=busfairTable.objects.all()
     print(obj)
     return render(request,'school/viewbusfair.html',{'fair':obj})

    
class Addbusfair(View):

    def get(self, request):
        students = studenttable.objects.all()
        return render(
            request,
            'school/addbusfair.html',
            {'studentname': students}
        )

    def post(self, request):
        student_id = request.POST.get('STUDENTID')
        fair = request.POST.get('fair')
        amount = request.POST.get('amount')
        date = request.POST.get('date')

        busfairTable.objects.create(
            STUDENTID=studenttable.objects.get(id=student_id),
            fair=fair,
            amount=amount,
            date=date
        )
        return redirect('/viewbusfair')


class deletefair(View):
    def get (self,request,id):
        obj=busfairTable.objects.get(id=id)
        obj.delete()
        return HttpResponse('''<script>alert(' succesfully deleted');window.location.href='/viewbusfair';</script>''')

class addbus(View):
    def get(self,request):
     c=routetable.objects.all()
     return render(request,'school/addbusdetails.html',{'routes':c})
    def post(self,request):
        busform=addbusform(request.POST)
        print(busform)
        if busform.is_valid():
            f=busform.save(commit=False)
            f.save()
            return HttpResponse('''<script>alert('registered succesfully');window.location.href='/viewbus';</script>''')



class viewbus(View):
    def get(self,request):
     bus=bustable.objects.all()
     return render(request,'school/viewbus.html',{'bu':bus})
    


from django.shortcuts import render, get_object_or_404
from .models import bustable, studenttable

# List all buses
def bus_list_view(request):
    buses = bustable.objects.all()
    return render(request, 'driver/bus_list.html', {'buses': buses})

# Show students for a selected bus
def bus_students_view(request, bus_id):
    bus = get_object_or_404(bustable, id=bus_id)
    students = studenttable.objects.filter(BUSID=bus)
    return render(request, 'driver/bus_students.html', {'bus': bus, 'students': students})
    
    

class deletebus(View):
    def get (self,request,id):
        obj=bustable.objects.get(id=id)
        obj.delete()
        return HttpResponse('''<script>alert(' succesfully deleted');window.location.href='/viewbus';</script>''')




    
class adddriver(View):
    def get(self,request):
        obj=bustable.objects.all()
        print(obj)
        
        return render(request,'school/driver.html',{'stu':obj})
    
 
    def post(self,request):
        parent=driverform(request.POST)
        if parent.is_valid():
            reg=parent.save(commit=False)
            parent=logintable.objects.create(username=reg.name,password=request.POST['password'],usertype='driver')
            reg.LOGINID=parent
            reg.save()
            return HttpResponse('''<script>alert('registered succesfully');window.location.href='/ViewDriver';</script>''')
class ViewDriver(View):
    def get(self,request):
     bus=drivertable.objects.all()
     return render(request,'school/viewdriver.html',{'dr':bus})    
    
class Parent(View):
    def get(self,request):
        obj=parenttable.objects.all()
        return render(request,'school/viewparents.html',{'parent':obj})    
 

class AddParent(View):
    def get(self, request):
        stu = studenttable.objects.all()
        return render(request,'school/parent.html',{'student': stu})
    
    def post(self,request):
        parent=parentform(request.POST)
        if parent.is_valid():
            reg=parent.save(commit=False)
            parent=logintable.objects.create(username=reg.Email,password=request.POST['password'],usertype='parent')
            reg.LOGINID=parent
            reg.save()
            return HttpResponse('''<script>alert('registered succesfully');window.location.href='/viewparents';</script>''')
    
    
    # def post(self,request):
    #     parentform=addparent(request.POST)
        # if parentform.is_valid():
        #     f=parentform.save(commit=False)
        #     username=request.POST['username']
        #     password=request.POST['password']
        #     if logintable.objects.filter(username=username).exists():
        #         return HttpResponse('''<script>alert('username already exists');window.location.href='/viewstudents';</script>''')
                                    
        #     else:
        #         login_obj=logintable.objects.create(username=username,password=password,usertype='parent')
        #         f.LOGINID=login_obj
        #         f.save()
        #         login_obj.save()
        #         return HttpResponse('''<script>alert('registered succesfully');window.location.href='/viewparents';</script>''')
            


# class viewparent(View):
#     def get(self,request):
#         obj=parenttable.objects.all()
#         print('***************************')
#         print(obj)
#         return render(request,'school/viewparents.html',{'':obj})    
    
class Viewstudents(View):
    def get(self,request):
        obj=studenttable.objects.all()
        print('***************************')
        print(obj)
        return render(request,'school/viewstudents.html',{'bus':obj})    
    
from .models import bustable

class Student(View):
    def get(self, request):
        form = studentform()
        buses = bustable.objects.all()

        print("Buses:", buses)
        print("Bus count:", buses.count())

        return render(request, 'school/student.html', {
            'form': form,
            'buses': buses
        })
    def post(self, request):
        bus_id = request.POST.get('BUSID')
        bus = bustable.objects.get(id=bus_id) if bus_id else None

        studenttable.objects.create(
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            admissno=request.POST.get('admissno'),
            RFIDNO=request.POST.get('RFIDNO'),
            classs=request.POST.get('classs'),
            Email=request.POST.get('Email'),
            BUSID=bus
        )
        return redirect('/viewstudents')


              
            
class EditStudent(View):
    def get(self, request, id):
        edit = studenttable.objects.get(id=id)
        buses = bustable.objects.all()
        return render(request, 'school/editstudent.html', {
            'edit': edit,
            'buses': buses
        })

    def post(self, request, id):
        edit = studenttable.objects.get(id=id)

        bus_id = request.POST.get('BUSID')
        edit.BUSID = bustable.objects.get(id=bus_id) if bus_id else None

        edit.name = request.POST.get('name')
        edit.age = request.POST.get('age')
        edit.admissno = request.POST.get('admissno')
        edit.RFIDNO = request.POST.get('RFIDNO')
        edit.classs = request.POST.get('classs')
        edit.Email = request.POST.get('Email')

        edit.save()
        return redirect('/viewstudents')

            
            
class delestudent(View):
    def get(self,request,id):
        try:
            c=studenttable.objects.get(id=id)
            c.delete()
            return HttpResponse('''<script> alert ("student deleted successfully");window.location='/viewstudents'</script>''')
        except studenttable.DoesNotExist:
            return HttpResponse('''<script> alert ("student deleted successfully");window.location='/viewstudents'</script>''')
        

class notification(View):
    def get(self,request):
        obj=notificationTable.objects.all()
        print(obj)
        return render(request,'school/notification.html',{'stu':obj})    
    

class viewrout(View):
    def get(self,request):
        c=routetable.objects.all()
        return render(request,'school/viewrout.html',{'rout':c}) 
    
class Accident(View):
    def get(self,request):
        c=BusAccidentTable.objects.all()
        return render(request,'school/accident.html',{'accident':c})   

class attendence(View):
    def get(self,request):
        c=studentattendencetable.objects.all()
        return render(request,'school/studentattendence.html',{'attendence':c})        


class addroute(View):
    def get(self,request):
        routes = routetable.objects.all()  # get all routes
        return render(request, 'add_bus.html', {'routes': routes})

    def post(self, request):
        source = request.POST.get('source')
        destination = request.POST.get('destination')
        routetable.objects.create(source=source, destination=destination)
        return redirect('addroute')   # reload GET

    
# class addstudentassign(View):
#     def get(self, request):
#         routes = routetable.objects.all()
#         return render(request, 'school/addstudentassign.html', {
#             'routes': routes
#         })

#     def post(self, request):
#         source = request.POST.get('source')
#         destination = request.POST.get('destination')

#         route = routetable.objects.filter(
#             source=source,
#             destination=destination
#         ).first()

#         buses = bustable.objects.filter(ROUTEID=route)
#         students = studenttable.objects.filter(route=route)

#         # if assigning
#         bus_id = request.POST.get('bus')
#         status = request.POST.get('status')

#         if bus_id:
#             studentassign.objects.create(
#                 BUSID_id=bus_id,
#                 status=status
#             )
#             return redirect('addstudentassign')

        return render(request, 'school/addstudentassign.html', {
            'routes': routetable.objects.all(),
            'selected_route': route,
            'buses': buses,
            'students': students
        })


class assignedbus(View):
    def get(self,request):
     bus=bustable.objects.all()
     return render(request,'driver/viewbusassigned.html',{'bu':bus})
    
class viewstudentparent(View):
    def get(self, request):
        stu = parentstudenttable.objects.all()
        print(stu)  # DEBUG
        return render(request, 'school/viewparentstudent.html', {'stu': stu})

class addstudentparent(View):

    def get(self, request):
        c = studenttable.objects.all()
        d = parenttable.objects.all()

        return render(
            request,
            'school/addstudentparent.html',
            {
                'student': c,
                'parent': d
            }
        )

    def post(self, request):
        student_id = request.POST.get('STUDENTID')
        parent_id = request.POST.get('PARENTID')

        parentstudenttable.objects.create(
            STUDENTID=studenttable.objects.get(id=student_id),
            PARENTID=parenttable.objects.get(id=parent_id)
        )

        return redirect('/studparent')
    
class Alert(View):
    def get(self,request):
        c=BusAccidentTable.objects.all().order_by('-time')
        return render(request,'administration/alert.html',{'alert':c})
    
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from datetime import datetime


# @method_decorator(csrf_exempt, name='dispatch')
# class attendancest(View):
#     def post(self, request):
#         from datetime import datetime
#         import json
#         from .models import studentattendencetable

#         now = datetime.now()

#         # Try JSON POST
#         try:
#             data = json.loads(request.body)
#             print(data)
#             status = (data.get('status') or "").capitalize()  # ensures "present" -> "Present"
#             print(staticmethod)
#             rfid = data.get('rfid')
#         except json.JSONDecodeError:
#             # fallback to form POST
#             status = request.POST.get('status', '').capitalize()
#             rfid = request.POST.get('rfid')

#         if not rfid or not status:
#             return HttpResponse("Missing RFID or status", status=400)
        


#         studentattendencetable.objects.update_or_create(
#             RFIDNO=rfid,
#             Attendence=status,
#             date=now.date(),
#             time=now.time()
#         )

#         print(f"Stored attendance: RFID={rfid}, status={status}")
#         return HttpResponse("Attendance stored")

@method_decorator(csrf_exempt, name='dispatch')
class attendancest(View):
    def post(self, request):
        now = datetime.now()

        # Try JSON POST first
        try:
            data = json.loads(request.body)
            print("POST DATA:", data)
            status = (data.get('status') or "").capitalize()  # normalize to "Present" or "Absent"
            rfid = data.get('rfid')
        except json.JSONDecodeError:
            # fallback to form POST
            status = request.POST.get('status', '').capitalize()
            rfid = request.POST.get('rfid')

        # Validate input
        if not rfid or not status:
            return HttpResponse("Missing RFID or status", status=400)

        # Update if record exists for this RFID today, else create new
        obj, created = studentattendencetable.objects.update_or_create(
            RFIDNO=rfid,
            date=now.date(),  # match today's date
            defaults={
                'Attendence': status,
                'time': now.time()  # update the time as well
            }
        )

        if created:
            print(f"Created new attendance: RFID={rfid}, status={status}")
        else:
            print(f"Updated existing attendance: RFID={rfid}, status={status}")

        return HttpResponse("Attendance stored/updated")


@method_decorator(csrf_exempt, name='dispatch')
class bus_status(View):
    def post(self, request):
        print('==============',request.POST)
        motor = request.POST.get('motor')
        accident = request.POST.get('accident')

        bus_id = 22
        now = datetime.now()

        BusAccidentTable.objects.create(
            BUSID=bustable.objects.get(id=bus_id),
            status=motor,
            Accident=accident,
            date=now.date(),
            time=now.time()
        )

        return HttpResponse("Bus status stored")
    
class busdetails(View):
    def get(self,request):
        c=bustable.objects.all()
        return render(request, 'driver/driver_bus_details.html',{'bus':c})


#//////////////////////////////////////////////////////////////////////////////////////     
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response


class parentreg_api(APIView):
    def post(self,request):
        print("########################3",request.data)
     
        user_serial=parentSerializer(data=request.data)
        login_serial=loginSerializer(data=request.data)

        data_valid=user_serial.is_valid()
        login_valid=login_serial.is_valid()

        if data_valid and login_valid:
            login_profile=login_serial.save(usertype='parent')

            #Assign the login profile to the UserTable and save the UserTable
            user_serial.save(loginid=login_profile)

            #Return the serilized user data in the response
            return Response(user_serial.data,status=status.HTTP_201_CREATED)
        
        return Response({
            'login_error': login_serial.errors if not login_valid else None,
            'user_error': user_serial.errors if not data_valid else None
        }, status=status.HTTP_400_BAD_REQUEST)
    
class LoginPage_api(APIView):
    def post(self,request):
        print(request.data)
        response_dict={}

        #get data from the request
        username=request.data.get("username")
        password=request.data.get("password")

        #valiate input
        if not username or not password:
            response_dict["message"]="Failed"
            return Response(response_dict,status=status.HTTP_400_BAD_REQUEST)
        #fetch the user from LoginTable
        t_user=logintable.objects.filter(username=username,password=password).first()

        if not t_user:
            response_dict["message"]="Failed"
            return Response(response_dict,status=status.HTTP_401_UNAUTHORIZED)
        
        else:
            response_dict["message"]="success"
            response_dict["login_id"]=t_user.id
            response_dict["Usertype"]=t_user.usertype

            return Response(response_dict,status=status.HTTP_200_OK)


    
class StudentByLogin(APIView):

    def get(self, request, id):
        parents = parentstudenttable.objects.filter(PARENTID__LOGINID__id=id)
        serializer = parentstudentSerializer(parents, many=True)
        print(serializer.data)
        return Response(serializer.data, status=status.HTTP_200_OK)

class StudentByRFID(APIView):

    def get(self, request, rfid):
        try:
            student = studenttable.objects.get(RFIDNO=rfid)
            serializer = studentbusSerializer(student)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except studenttable.DoesNotExist:
            return Response(
                {"message": "Student not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
# class ParentBusFeeView(APIView):

#     def get(self, request, id):
#         fees = busfairTable.objects.filter(STUDENTID__id=id)
#         serializer = busfairTableSerializer(fees, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)


#     def post(self, request, id):
#         print("POST DATA:", request.data)

#         amount = request.data.get('amount')

#         if amount is None:
#             return Response(
#                 {"error": "amount required"},
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         try:
#             # 🔥 use URL id as fee_id
#             fee = busfairTable.objects.get(STUDENTID__id=id)
#         except busfairTable.DoesNotExist:
#             return Response(
#                 {"error": "Fee record not found"},
#                 status=status.HTTP_404_NOT_FOUND
#             )

#         fee.amount = float(amount)
#         fee.save()   # 🔥 auto status update here

#         return Response(
#             {
#                 "message": "Payment successful",
#                 "student": fee.STUDENTID.name,
#                 "fair": fee.fair,
#                 "amount_paid": fee.amount,
#                 "status": fee.status
#             },
#             status=status.HTTP_200_OK
#         )

class ParentBusFeeView(APIView):

    def get(self, request, id):
        fees = busfairTable.objects.filter(STUDENTID__id=id)
        serializer = busfairTableSerializer(fees, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, id):
        print("POST DATA:", request.data)

        amount = request.data.get('amount')

        if amount is None:
            return Response(
                {"error": "amount required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            fee = busfairTable.objects.get(STUDENTID__id=id)
        except busfairTable.DoesNotExist:
            return Response(
                {"error": "Fee record not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # 🔥 ADD AMOUNT (PARTIAL PAYMENT SUPPORT)
        current_amount = fee.amount or 0
        fee.amount = float(current_amount) + float(amount)

        fee.save()   # 🔥 auto status update

        return Response(
            {
                "message": "Payment successful",
                "student": fee.STUDENTID.name,
                "fair": fee.fair,
                "total_paid": fee.amount,
                "remaining": max(fee.fair - fee.amount, 0),
                "status": fee.status
            },
            status=status.HTTP_200_OK
        )




class ParentBusStatusAPI(APIView):

     def get(self, request, id):
        """
        Parent can view bus status using LOGINID
        """

        statuses = busstatus.objects.filter(
            BUSID__id=id
        ).order_by('-date', '-time')

        print("Parent ID:", id)
        print("Statuses Count:", statuses.count())
        print("Statuses:", statuses)

        serializer = busstatusSerializer(statuses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)






class ParentAttendanceAPI(APIView):

    def get(self, request, id):
        """
        Parent views student attendance using BUSID or LOGINID
        """

        # get students for the bus / parent
        students = studenttable.objects.filter(BUSID__id=id)

        if not students.exists():
            return Response(
                {"message": "No students found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # get attendance using RFID
        attendance = studentattendencetable.objects.filter(
            RFIDNO__in=students.values_list('RFIDNO', flat=True)
        ).order_by('-date', '-time')

        serializer = AttendanceSerializer(attendance, many=True)  
        return Response(serializer.data, status=status.HTTP_200_OK)




class BusAccidentStatusAPI(APIView):

    # 🔹 GET accident status
    def get(self, request):
        bus_id = request.GET.get('BUSID')

        if bus_id:
            accidents = BusAccidentTable.objects.filter(
                BUSID__id=bus_id
            ).order_by('-date', '-time')
        else:
            accidents = BusAccidentTable.objects.all().order_by(
                '-date', '-time'
            )

        serializer = BusAccidentSerializer(accidents, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # 🔹 POST update accident status
    def post(self, request):
        bus_id = request.data.get('BUSID')
        action = request.data.get('action')  # stop / continue

        if not bus_id or not action:
            return Response(
                {"error": "BUSID and action required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        accident, created = BusAccidentTable.objects.get_or_create(
            BUSID_id=bus_id,
            date=timezone.now().date(),
            defaults={
                'status': 'running',
                'Accident': 'pending'
            }
        )

        if action == 'stop':
            accident.Accident = 'stop'
            accident.status = 'stopped'

        elif action == 'continue':
            accident.Accident = 'continue'
            accident.status = 'running'

        else:
            return Response(
                {"error": "Invalid action (use stop or continue)"},
                status=status.HTTP_400_BAD_REQUEST
            )

        accident.time = timezone.now().time()
        accident.save()

        serializer = BusAccidentSerializer(accident)
        return Response(serializer.data, status=status.HTTP_200_OK)





