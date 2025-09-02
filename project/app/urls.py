from django.urls import path
from .import views
from .views import Stu_List
from .views import Stu_Detail
urlpatterns=[
    # path("stu_info/<int:pk>",views.stu_details,name='name'),
    # path('stu_list/',views.stu_list,name='stu_list'),
    # path('stu_detail/<int:pk>',views.stu_details,name='stu_detail')
    path('Stu_List/', Stu_List.as_view(),name='Stu_list'),
    path('stu_detail/<int:pk>/',Stu_Detail.as_view(),name='stu_detail')
]