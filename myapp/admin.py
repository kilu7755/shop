from django.contrib import admin # type: ignore

# Register your models here.
from .models import *
admin.site.register(Student)
admin.site.register(product)
admin.site.register(Category)