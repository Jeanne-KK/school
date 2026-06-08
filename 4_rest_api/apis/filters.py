from django_filters import FilterSet, filters
from .models import School, Classroom, Teacher, Student


# code here
class SchoolFilter(FilterSet):
    name = filters.CharFilter(field_name='full_name', lookup_expr='icontains')

    class Meta:
        model = School
        fields = ['name']


class ClassroomFilter(FilterSet):
    class Meta:
        model = Classroom
        fields = ['school']


class TeacherFilter(FilterSet):
    school = filters.NumberFilter(field_name='teacherclassroom__classroom__school')
    classroom = filters.NumberFilter(field_name='teacherclassroom__classroom')
    first_name = filters.CharFilter(field_name='first_name', lookup_expr='icontains')
    last_name = filters.CharFilter(field_name='last_name', lookup_expr='icontains')

    class Meta:
        model = Teacher
        fields = ['school', 'classroom', 'first_name', 'last_name', 'gender']


class StudentFilter(FilterSet):
    school = filters.NumberFilter(field_name='classroom__school')
    classroom = filters.NumberFilter(field_name='classroom')
    first_name = filters.CharFilter(field_name='first_name', lookup_expr='icontains')
    last_name = filters.CharFilter(field_name='last_name', lookup_expr='icontains')

    class Meta:
        model = Student
        fields = ['school', 'classroom', 'first_name', 'last_name', 'gender']
