from django.contrib import admin

# Register your models here.
from database.models import Staff

class StaffAdmin(admin.ModelAdmin):
	list_listview=('sname','sadd','suserid','spass','simg')
admin.site.register(Staff,StaffAdmin)	