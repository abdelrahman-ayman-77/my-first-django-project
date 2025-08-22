from django.db import models


class Category(models.Model):
    name=models.CharField( max_length=50)
    def __str__(self):
        return self.name
    
class Device(models.Model):
    name=models.CharField( max_length=50)
    price=models.IntegerField(default=0)
    content=models.TextField(default='',blank=True,null=True)
    image=models.ImageField( upload_to='photos/%y/%m/%d', height_field=None, width_field=None, max_length=None)
    sale=models.BooleanField(default=False)
    price_on_sale=models.IntegerField(default=0)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,default=1)


    
    def __str__(self):
        return self.name
    
    class Meta:    
        ordering = ['-price']

class Order(models.Model):   
    product=models.ForeignKey(Device,on_delete=models.CASCADE)
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)
    status=models.BooleanField(default=False)

    def __str__(self):
        return self.product