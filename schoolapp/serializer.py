from rest_framework.serializers import ModelSerializer

from .models import *
from rest_framework import serializers

class loginSerializer(ModelSerializer):

    class Meta:
        model = logintable
        fields = '__all__'

class routeSerializer(ModelSerializer):

    class Meta:
        model = routetable
        fields = '__all__'


class busSerializer(ModelSerializer):

    class Meta:
        model = bustable
        fields = '__all__'

class studentSerializer(ModelSerializer):
   
    class Meta:
        model = studenttable
        fields = ['id','name', 'age', 'admissno', 'RFIDNO', 'classs', 'Email']
        
class busDriveSerializer(ModelSerializer):

    class Meta:
        model = busDrive
        fields = '__all__'
        
class parentSerializer(ModelSerializer):
    STUDENTID = studentSerializer(read_only=True)
    busid = serializers.CharField(
        source='STUDENTID.BUSID.id', read_only=True
    )  

    class Meta:
        model = parenttable
        fields = ['name', 'Email', 'mobileneno', 'STUDENTID', 'busid']

class parentstudentSerializer(ModelSerializer):
    parent = parentSerializer(source='PARENTID', read_only=True)
    student = studentSerializer(source='STUDENTID', read_only=True)
    busid = serializers.CharField(
        source='STUDENTID.BUSID.id', read_only=True
    )
    class Meta:
        model=parentstudenttable
        fields = ['parent', 'student', 'busid']
        
class busstatusSerializer(ModelSerializer):

    class Meta:
        model = busstatus
        fields = '__all__'   

class drivertableSerializer(ModelSerializer):

    class Meta:
        model = drivertable
        fields = '__all__'  


class complaintTableSerializer(ModelSerializer):

    class Meta:
        model = complaintTable
        fields = '__all__'     
        
                          
class busfairTableSerializer(ModelSerializer):
    student_name = serializers.CharField(
        source='STUDENTID.name', read_only=True
    )

    class Meta:
        model = busfairTable
        fields = ['fair', 'student_name', 'status', 'date','amount']   
        

class notificationSerializer(ModelSerializer):

    class Meta:
        model = notificationTable
        fields = '__all__'     
    

class accountSerializer(ModelSerializer):

    class Meta:
        model = accounttable
        fields = '__all__'       

class studentbusSerializer(ModelSerializer):

    class Meta:
        model = studentbusModel
        fields = '__all__'               

class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = studentattendencetable
        fields = '__all__'


class BusAccidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusAccidentTable
        fields = '__all__'
