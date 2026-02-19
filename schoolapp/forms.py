from django.forms import ModelForm
from .models import *


# class studentregform(ModelForm):
#     class Meta:
#         model=studenttable
#         fields='__all__'

class studentform(ModelForm):
    class Meta:
        model=studenttable
        fields='__all__'
from django.forms import ModelForm
from .models import busfairTable

class busfairform(ModelForm):
    class Meta:
        model = busfairTable
        # Use the correct model field names
        fields = ['fair', 'date', 'STUDENTID', 'status','amount']


class addbusform(ModelForm):
    class Meta:
         model=bustable
         fields=[ 'busno', 'ROUTEID']

class studparentForm(ModelForm):
    class Meta:
         model=bustable
         fields='__all__'        

class parentform(ModelForm):
    class Meta:
        model=parenttable
        fields=['name','Email','mobileneno','STUDENTID']


class driverform(ModelForm):
    class Meta:
        model=drivertable
        fields=['name','BUSID','mobileno']

class routeform(ModelForm):
    class Meta:
        model=routetable
        fields=['source','destination']



# class assignform(ModelForm):
#     class Meta:
#         model=studentassign
#         fields=['BUSID','status']




# class BusSelectForm(ModelForm):
#     bus = ModelChoiceField(queryset=bustable.objects.all(), required=False, empty_label="All Buses")


