from django.db import models

# Create your models here.

class MB_suppliment(models.Model):
    name=models.CharField(max_length=300)
    img=models.ImageField(upload_to='images/')
    prize=models.FloatField()
    mrp=models.FloatField()
    discount=models.IntegerField()

    def __str__(request):
        return f" self.name"

from django.contrib.auth.models import User
class cart(models.Model):
    uid=models.ForeignKey(User,on_delete= models.CASCADE,db_column="uid")
    pid= models.ForeignKey(MB_suppliment, on_delete= models.CASCADE,db_column="pid")
    qty=models.IntegerField(default=1)

class order(models.Model):
    order_id=models.CharField(max_length=50)
    uid=models.ForeignKey(User,on_delete=models.CASCADE,db_column='uid')
    pid=models.ForeignKey(MB_suppliment,on_delete=models.CASCADE,db_column='pid')
    qty=models.IntegerField(default=1)