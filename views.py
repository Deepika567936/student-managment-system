from django.shortcuts import render,redirect
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from django.core.paginator import Paginator
from .models import Profile_Model,Department
from .forms import Student_Form,Deaprtment_Form
from .forms import Password_Change
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from .forms import Register_Form
from django.contrib.auth.models import User
from .models import Student3
from django.shortcuts import get_object_or_404
from .forms import Login_Form
from django.contrib import messages
from .forms import Profile_Form
from .serializers import Stu_serial
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
import matplotlib.pyplot as plt
from django.conf  import settings 
import os
@login_required
def inserts(request):
    if request.method=='POST':
      form =   Student_Form(request.POST,request.FILES)
      if form.is_valid():
         name = form.cleaned_data['name']
         math = form.cleaned_data['math']
         science = form.cleaned_data['science']
         english = form.cleaned_data['english']
         department = form.cleaned_data['department']
         profile = form.cleaned_data['profile']
         data = Student3.objects.create(user=request.user,name=name,math=math,science=science,english=english,department=department,profile=profile)
         data.save()
         return redirect('home')
      else:
         return HttpResponse('invalid data')
    else:
     form = Student_Form()
    return render(request,'form.html',{"form":form})
@login_required
def dept1(request):
  if request.method=='POST':
    form = Deaprtment_Form(request.POST)
    if form.is_valid():
      form.save()
      return redirect('home')
  else:
    form = Deaprtment_Form()
  return render(request,'department.html',{"form":form})
@login_required
def home(request):
  #search student
  query = request.GET.get('quer')
  if query:
   fetch =  Student3.objects.filter(user=request.user,name__icontains = query)
  else:
   fetch =  Student3.objects.filter(user=request.user) 
   fetch = sorted(fetch,key=lambda x : x.gpa(),reverse=True)
   total_students = len(fetch)   
   total_gpa  = 0
   pass_students = 0
   fail_students = 0
  for i in fetch:
    total_gpa = total_gpa + i.gpa()
    if i.status()=='Pass':
      pass_students = pass_students+1
    else:
      fail_students = fail_students+1
  if total_students > 0:
    avg_gpa = round(total_gpa / total_students,2)
  else:
    avg_gpa = 0
  students = Student3.objects.filter(user = request.user)
  department = request.GET.get("department")
  if department:
    students = students.filter(department__name=department)
  departments = Department.objects.all()
  student4 = Student3.objects.filter(user=request.user)
  g = request.GET.get("grade")
  grade_stu = []
  if g:
    for i in student4:
      if i.grade()==g:
        grade_stu.append(i)
  else:
    grade_stu = student4
  context = {
    "student4":grade_stu
      }

  maximum = 0
  science_max = 0
  english_max = 0
  math_student = None
  english_student = None
  science_student = None
  for i in students:
       if maximum <i.math:
        maximum = i.math     
        math_student = i  
       if science_max <i.science:
         science_max= i.science
         science_student = i
       if english_max <i.english:
          english_max= i.english
          english_student = i
          

  paginator = Paginator(fetch,5)
  page = request.GET.get("page")
  fetch5 = paginator.get_page(page)

       

   
  

    
    
  return render(request,'display.html', context={"fetch":fetch,"math_student":math_student,"science_student":science_student,"english_student":english_student,"fetch5":fetch5,"maximum":maximum,"student4":grade_stu,"science_max":science_max,"english_max":english_max,"departments":departments,"total_students":total_students,"avg_gpa":avg_gpa,"pass_students":pass_students,"fail_students":fail_students})
@login_required
def update(request,id):
   data = get_object_or_404(Student3,id=id)
   if request.method=='POST':
    form = Student_Form(request.POST,request.FILES,instance = data,)
    if form.is_valid():
       form.save()
       return redirect('home')
    else:
     
      return HttpResponse('invalid data')
   else:
     form = Student_Form(instance=data)
   return render(request,'update.html',{"form":form})
@login_required
def deletesdata(request,id):
   yes = get_object_or_404(Student3, id=id)
   yes.delete()
   return redirect('home')
def register_view(request):
  if request.method=='POST':
   form =  Register_Form(request.POST)
   if form.is_valid():
    username =  form.cleaned_data['username']
    email = form.cleaned_data['email']
    password = form.cleaned_data['password']
    user = User(username=username,email=email)
    user.set_password(password)
    user.save()
    return redirect('login')  
  else:
   form = Register_Form()
  return render(request,'register.html',{"form":form})

def Login_view(request):
  if request.method=='POST':
    form = Login_Form(request,data=request.POST)
    if form.is_valid():
      user = form.get_user()
      login(request,user)
      return redirect('home')      
  else:
    form = Login_Form()
  return render(request,'login.html',{"form":form})
def Logout_view(request):
  logout(request)
  return redirect('login')
@login_required
def profile_view(request):
  user = request.user
  profile,created= Profile_Model.objects.get_or_create(user=request.user)

  return render(request,"profile.html",{"user":user,"profile":profile})
@login_required
def change_password(request):
  if request.method=='POST':
   form =  Password_Change(request.user,request.POST)
   if form.is_valid():
    user = form.save()
    update_session_auth_hash(request,user)
   
    
    return redirect('profile')
  else:
    form = Password_Change(request.user)
  return render(request,"password_change.html",{"form":form})
@login_required
def profile1(request):
   profile,created= Profile_Model.objects.get_or_create(user=request.user)
   if request.method=='POST':
    #if user prfile exist then get 
   
     form = Profile_Form(request.POST,request.FILES,instance=profile)
     if form.is_valid():
      form.save()
     
      return redirect('profile')
   else:
    form =  Profile_Form(instance=profile)
   return render(request,'profileform.html',{"form":form,"profile":profile})
#profile models

#student api
class StudentApi(APIView):
  permission_classes = [IsAuthenticated]
  def get(self,request):
   
    datafetch = Student3.objects.filter(user=request.user)
    serializer = Stu_serial(datafetch,many=True)
    
    return Response({"data":serializer.data})
class UserApi(APIView):
  permission_classes=[IsAuthenticated]
  def post(self,request):
    serializer = Stu_serial(data=request.data)
    if serializer.is_valid():
     
      serializer.save(user=request.user)
      return Response(serializer.data)
    return Response(serializer.errors)
class Update(APIView):
  permission_classes = [IsAuthenticated]
  def put(self,request,pk):
   student =  get_object_or_404(Student3,pk=pk)
   serializer = Stu_serial(student,data=request.data)
   if serializer.is_valid():
        
         serializer.save()
         return Response(serializer.data)
   return Response(serializer.errors)
class optional(APIView):
  permission_classes = [IsAuthenticated]

  def patch(self,request,pk):
      student =  get_object_or_404(Student3,user=request.user,pk=pk)
      serializer = Stu_serial(student,data=request.data,partial=True)
      if serializer.is_valid():
            
             serializer.save()
             return Response(serializer.data)
      return Response(serializer.errors)
class deletedata(APIView):
  permission_classes = [IsAuthenticated]
  def delete(self,request,pk):
    student = get_object_or_404(Student3,user=request.user,id=pk)
    student.delete()
    return redirect('home')
@login_required
def reports1(request):

    us = Student3.objects.filter(user=request.user)

    # ---------------- BAR CHART ----------------

    name = [i.name for i in us]
    marks = [i.total() for i in us]

    plt.figure(figsize=(8, 5))

    plt.bar(
        name,
        marks,
        label=marks,
        color="#6c63FF",
        width=0.6
    )

    for i in range(len(marks)):
        plt.text(
            i,
            marks[i],
            str(marks[i]),
            ha="center"
        )

    plt.legend()
    plt.grid()
    plt.xlabel("Student Name")
    plt.ylabel("Total Marks")

    graph_path = os.path.join(
        settings.MEDIA_ROOT,
        "student_marks.png"
    )

    plt.savefig(graph_path)
    plt.close()


    # ---------------- PASS / FAIL ----------------

    pass_count = 0
    fail_count = 0

    for i in us:

        if i.status() == "Pass":
            pass_count += 1
        else:
            fail_count += 1


    # ---------------- PIE CHART ----------------

    plt.figure(figsize=(5, 5))

    plt.pie(
        [pass_count, fail_count],
        labels=["PASS", "FAIL"],
        autopct="%1.1f%%",shadow=True,
        explode=[0.1, 0.0]
    )

    plt.axis("equal")

    graph_path1 = os.path.join(
        settings.MEDIA_ROOT,
        "pass-fail.png"
    )

    plt.savefig(graph_path1)
    plt.close()
    #-----------------Hisrogram------------
   
    plt.figure(figsize=(7, 5))
   
    plt.hist(marks,bins=5,edgecolor='black')
    plt.xlabel("Marks")
    plt.ylabel("Number of students")
    graph_path2 = os.path.join(
            settings.MEDIA_ROOT,
            "frequency.png"
        )
    plt.savefig(graph_path2)
    plt.close()
    #-------------line
    plt.plot(name,marks,marker='o')
   
    plt.xlabel("Student Name")
    plt.ylabel("Marks")

    line_path = os.path.join(
    settings.MEDIA_ROOT,
    "student-line.png"
    )

    plt.savefig(line_path)
    plt.close()
    

#---------------
    plt.figure(figsize=(7, 5))
    math_marks = [i.math for i in us]
    science_marks = [i.science for i in us]
    plt.scatter(math_marks,science_marks)
    plt.xlabel('Math Marks')
    plt.ylabel("Science Marks")
    plt.grid()
    scatter_path = os.path.join(settings.MEDIA_ROOT,'scatter_graph.png')
    plt.savefig(scatter_path)
    plt.close()



    # ---------------- REPORTS PAGE ----------------

    return render(
        request,
        "reports.html",
        {
            "graph_url": settings.MEDIA_URL + "student_marks.png",
            "pie_graph_url": settings.MEDIA_URL + "pass-fail.png",
            'hist_student_url':settings.MEDIA_URL+"frequency.png",
            'line':settings.MEDIA_URL+"student-line.png",
            'scatter':settings.MEDIA_URL+"scatter_graph.png"

        }
    )


   #png save location

 



  





    

   
   
# Create your views here.
