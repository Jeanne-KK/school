from rest_framework import viewsets
from apis.models import TeacherClassroom
from apis.serializers import TeacherClassroomSerializer


class TeacherClassroomViewSet(viewsets.ModelViewSet):
    queryset = TeacherClassroom.objects.all()
    serializer_class = TeacherClassroomSerializer
