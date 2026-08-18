from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView,RetrieveUpdateDestroyAPIView
from userapp.models import Student
from userapp.serializers import StudentSerializer

class UserCreateView(CreateAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer
  
  
class UserListView(ListAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer
  

class UserDetailView(RetrieveAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer
  
class UserUpdateView(UpdateAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer
  
class UserDeleteView(DestroyAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer
  
  
  
# Mixins
class RetreiveUpdateDelete(RetrieveUpdateDestroyAPIView):
  queryset = Student.objects.all() 
  serializer_class = StudentSerializer