from django.urls import path
from .import views
from .views import UserApi,Update,optional,StudentApi,deletedata,Login_view,home,inserts,update,deletesdata,reports1,register_view,Logout_view,profile_view,change_password,profile1,dept1
urlpatterns = [ path('',Login_view,name='login'),
               path('fetch/',home,name='home'),
               path('insert/',inserts,name='inserts'),
               path('updateid/<int:id>',update,name='update'),
               path('delete/<int:id>',deletesdata,name='deletesdata'),
               path('register/',register_view,name='register'),
               
                path('logout/',Logout_view,name='logout'),
                path('profile/',profile_view,name='profile'),
                path('change1/',change_password,name='change'),
                path('upload/',profile1,name='upload'),
                path('dept1/',dept1,name='dept'),
                path('user1/',UserApi.as_view(),name='userapi'),
                path('get/',StudentApi.as_view(),name='studentapi'),
                path('update/<int:pk>/',Update.as_view(),name='updates'),
                path('opti/<int:pk>/',optional.as_view(),name='optional'),
                path('delete/<int:pk>/',deletedata.as_view(),name='delete'),
                path('report/',views.reports1,name='reports'),
           

               

               ]