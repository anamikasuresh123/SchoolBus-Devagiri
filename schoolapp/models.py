from django.db import models

# Create your models here.

class logintable(models.Model):
    username=models.CharField(max_length=30,blank=True,null=True)
    password=models.CharField(max_length=30,blank=True,null=True)
    usertype=models.CharField(max_length=30,blank=True,null=True)

class routetable(models.Model):
    source = models.CharField(max_length=100,blank=True,null=True)
    destination=models.CharField(max_length=100,blank=True,null=True)

class bustable(models.Model):
    busno=models.CharField(max_length=100,blank=True,null=True)
    ROUTEID=models.ForeignKey(routetable,on_delete=models.CASCADE,null=True,blank=True)

class studenttable(models.Model):
    name=models.CharField(max_length=30,blank=True,null=True)
    age=models.IntegerField(blank=True,null=True)
    admissno=models.IntegerField(blank=True,null=True)
    RFIDNO=models.CharField(max_length=100,blank=True,null=True)
    classs=models.CharField(max_length=100,blank=True,null=True)
    Email=models.CharField(max_length=100,blank=True,null=True)
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,null=True,blank=True)



class busDrive(models.Model):
    phone=models.BigIntegerField(blank=True,null=True)
    route=models.CharField(max_length=30,blank=True,null=True)
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,null=True,blank=True)
    LOGINID=models.ForeignKey(logintable,on_delete=models.CASCADE,null=True,blank=True)   
    

# class busfare(models.Model):
#     busfare=models.IntegerField(blank=True,null=True)
#     lastdate=models.DateField(blank=True,null=True)
#     STUDENTID=models.ForeignKey(studenttable,on_delete=models.CASCADE,null=True,blank=True)
#     status=models.CharField(max_length=30,blank=True,null=True)


    
class parenttable(models.Model):
    name=models.CharField(max_length=30,blank=True,null=True)
    Email=models.CharField(max_length=30,blank=True,null=True)
    mobileneno=models.IntegerField(blank=True,null=True)
    STUDENTID=models.ForeignKey(studenttable,on_delete=models.CASCADE,null=True ,blank=True)
    LOGINID=models.ForeignKey(logintable,on_delete=models.CASCADE,null=True,blank=True)
  

# class studentassign(models.Model):
#     BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,null=True,blank=True)
#     status=models.CharField(max_length=30,blank=True,null=True,default='pending')

class busstatus(models.Model):
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,null=True,blank=True)
    status=models.CharField(max_length=30,blank=True,null=True,default='pending')
    date=models.DateField(blank=True,null=True)
    time=models.TimeField(blank=True,null=True)
    message=models.CharField(max_length=30,blank=True,null=True)
    LOGINID=models.ForeignKey(logintable,on_delete=models.CASCADE,null=True,blank=True)


class drivertable(models.Model):
    name=models.CharField(max_length=30,blank=True,null=True)
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,blank=True,null=True)
    mobileno=models.BigIntegerField(blank=True,null=True)
    LOGINID=models.ForeignKey(logintable,on_delete=models.CASCADE,blank=True,null=True)

class complaintTable(models.Model):
    replay=models.CharField(max_length=30,blank=True,null=True)
    complaint=models.CharField(max_length=30,blank=True,null=True)
    PARENTID=models.ForeignKey(parenttable,on_delete=models.CASCADE,blank=True,null=True)

    date=models.DateField(blank=True,null=True)


class busfairTable(models.Model):
    fair = models.IntegerField(blank=True, null=True)
    STUDENTID = models.ForeignKey(
        studenttable, on_delete=models.CASCADE, blank=True, null=True
    )
    status = models.CharField(
        max_length=30, blank=True, null=True, default='pending'
    )
    date = models.DateField(blank=True, null=True)
    amount = models.FloatField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # 🔥 Auto status logic
        if self.amount is not None and self.fair is not None:
            if float(self.amount) >= float(self.fair):
                self.status = 'completed'
            else:
                self.status = 'pending'

        super().save(*args, **kwargs)



class notificationTable(models.Model):
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,blank=True,null=True)
    latitude=models.FloatField(blank=True,null=True)
    longitude=models.FloatField(blank=True,null=True)
    speed=models.IntegerField(blank=True,null=True)
    weightstatus=models.CharField(max_length=30,blank=True,null=True)
    doorstatus=models.CharField(max_length=30,blank=True,null=True)
    message=models.CharField(max_length=30,blank=True,null=True)
    date=models.DateField(blank=True,null=True)


class accounttable(models.Model):
    STUDENTID=models.ForeignKey(studenttable,on_delete=models.CASCADE,blank=True,null=True)
    balanceamount=models.FloatField(blank=True,null=True)


class studentbusModel(models.Model):
    classs = models.CharField(max_length=100, blank=True, null=True)
    STUDENTID = models.ForeignKey(studenttable, on_delete=models.CASCADE, blank=True, null=True)
    BUSID = models.ForeignKey(bustable, on_delete=models.CASCADE, blank=True, null=True)
    phone = models.BigIntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.STUDENTID} - {self.BUSID}"




class parentstudenttable(models.Model):
    STUDENTID=models.ForeignKey(studenttable,on_delete=models.CASCADE,blank=True,null=True)
    PARENTID=models.ForeignKey(parenttable,on_delete=models.CASCADE,blank=True,null=True)



class BusAccidentTable(models.Model):
    BUSID=models.ForeignKey(bustable,on_delete=models.CASCADE,blank=True,null=True)
    status=models.CharField(max_length=30,blank=True,null=True,default='pending')
    Accident=models.CharField(max_length=30,blank=True,null=True,default='pending')
    date=models.DateField(blank=True,null=True)
    time=models.TimeField(blank=True,null=True)


class studentattendencetable(models.Model):
    Attendence=models.CharField(max_length=30,blank=True,null=True,default='pending')
    RFIDNO=models.CharField(max_length=100,blank=True,null=True)
    date=models.DateField(blank=True,null=True)
    time=models.TimeField(blank=True,null=True)


from django.contrib.auth.models import User

class Driver(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    assigned_bus = models.ForeignKey('bustable', on_delete=models.CASCADE, null=True, blank=True)

    




    






    



    








    






    






