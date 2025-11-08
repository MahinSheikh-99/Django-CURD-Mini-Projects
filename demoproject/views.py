from django.http import HttpResponse
from django.shortcuts import render
from django.http import HttpResponseRedirect

# Import data table from database model
from database.models import Staff

def home_page(request):
	return render(request,'home.html')

# SignUp page
def signup_page(request):
	return render(request,'signup.html')

def signup_submit(request):
	sname=request.POST["sname"]
	sadd=request.POST["sadd"]
	suserid=request.POST["suserid"]
	spass=request.POST["spass"]
	simg=request.FILES["simg"]
	response=Staff(sname=sname,sadd=sadd,suserid=suserid,spass=spass,simg=simg)
	response.save()

	return render(request,'login.html')

# Login Page
def login_page(request):
	return render(request,'login.html')

def login_submit(request):
	suserid=request.GET["suserid"]
	spass=request.GET["spass"]

	empdata=Staff.objects.get(suserid=suserid,spass=spass)

	data={
		'empdata':empdata
	}
	return render(request,'welcome.html',data)

# My Profile
def my_profile(request,userid):
	
	empdata=Staff.objects.get(suserid=userid)
	data={
 		'empdata':empdata
	}
	return render(request,'my_profile.html',data)

def update_profile(request):
	suserid=request.POST["suserid"]
	empdata=Staff.objects.get(suserid=suserid)

	empdata.sname=request.POST["sname"]
	empdata.sadd=request.POST["sadd"]
	empdata.spass=request.POST["spass"]
	empdata.simg=request.FILES["simg"]

	empdata.save()

	return HttpResponseRedirect('/showall/')
	

# Show Data
def showall(request):
	empdata=Staff.objects.all()
	data={
		'empdata':empdata
	}
	return render(request,'showall.html',data)

def show_profile(request,userid):
	
	empdata=Staff.objects.get(suserid=userid)
	data={
 		'empdata':empdata
		 }
	return render(request,'my_profile.html',data)

# Search Data
def search_page(request):
	return render(request,'search_page.html')

def search_data(request):
	value = request.GET['evalue']
	search = request.GET['search']

	if(search=="1"):
		empdata=Staff.objects.get( suserid=value)
	else:
		empdata=Staff.objects.get(sname=value)

	data={
			'empdata':empdata
		}
	return render(request,'search_data.html',data)

# Delete Data

def delete_data(request,userid):
	
	empdata=Staff.objects.get(suserid=userid)
	empdata.delete()
	return HttpResponseRedirect('/showall/')
	