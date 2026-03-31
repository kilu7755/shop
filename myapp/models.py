from django.db import models # type: ignore

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    address = models.TextField(max_length=200)
    phone_number = models.CharField(max_length=15)
    def __str__(self):
        return self.name
    


#product
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class product(models.Model):
    name=models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE,related_name="products",null=True,blank=True)
    # description = models.TextField()
    image=models.ImageField(upload_to="image")
    price=models.IntegerField()
    def __str__(self):
        return self.name