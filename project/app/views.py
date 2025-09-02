from app.models import Student
from .serializers import Stu_serealizers
from rest_framework import generics


class Stu_List(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = Stu_serealizers


class Stu_Detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = Stu_serealizers