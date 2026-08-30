from django import forms
from .models import Student3,Department
from .models import Profile_Model
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
class Student_Form(forms.ModelForm):
    class Meta:
        model = Student3
        fields = ['name','math','science','english','department','profile']
    def __init__(self,*args, **kwargs):
        super().__init__(*args,**kwargs)
        for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})
class Register_Form(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','email','password']
    def __init__(self,*args, **kwargs):
        super().__init__(*args,**kwargs)
        for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})
            #Authenticationform already include fields in usernameand password field for
            #designng this fields
class Login_Form(AuthenticationForm):
     def __init__(self,*args, **kwargs):
        super().__init__(*args,**kwargs)
        for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})
class Password_Change(PasswordChangeForm):
     def __init__(self,*args, **kwargs):
        super().__init__(*args,**kwargs)
        for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})
class Profile_Form(forms.ModelForm):
    class Meta:
        model = Profile_Model
        fields= ['image']
    def __init__(self,*args, **kwargs):
         super().__init__(*args,**kwargs)
         for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})
class Deaprtment_Form(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']
        def __init__(self,*args, **kwargs):
         super().__init__(*args,**kwargs)
         for i in self.fields:
            self.fields[i].widget.attrs.update({'class':'form-control'})



    


       
