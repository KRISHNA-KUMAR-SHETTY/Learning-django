from django.urls import path
from . import views

urlpatterns=[
    path('new/',views.new),
    path('stddetails/',views.student_details),
    path('greater/',views.greater_than),
    path('input/<int:n>/', views.inputgreat),
    path('input/<int:a>/<int:b>/<int:c>', views.sample1),
    path('identify/<str:ch>/',views.sample2),
    path('loop1/',views.sample3),
    path('loop2/',views.sample4),
    path('loop3/',views.sample5),
    path('css/',views.smaple6),
    path('recipes/',views.sample7),
    path('one_recipe/<int:id>/',views.sample8, name='one_recipe'),
    path('base/',views.base),
]