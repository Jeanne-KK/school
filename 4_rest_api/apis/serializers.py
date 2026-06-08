from rest_framework import serializers
from .models import School, Classroom, Teacher, Student, TeacherClassroom


# code here
class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = '__all__'


class SchoolDetailSerializer(serializers.ModelSerializer):
    classroom_count = serializers.SerializerMethodField()
    teacher_count = serializers.SerializerMethodField()
    student_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = '__all__'

    def get_classroom_count(self, obj):
        return obj.classroom_set.count()

    def get_teacher_count(self, obj):
        return Teacher.objects.filter(teacherclassroom__classroom__school=obj).distinct().count()

    def get_student_count(self, obj):
        return Student.objects.filter(classroom__school=obj).count()


class ClassroomSerializer(serializers.ModelSerializer):
    school = SchoolSerializer(read_only=True)
    school_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Classroom
        fields = ['id', 'grade', 'room', 'school', 'school_id', 'created_at', 'updated_at']

    def validate(self, data):
        school_id = data.get('school_id')
        grade = data.get('grade')
        room = data.get('room')

        # ถ้าโรงเรียนเดียวกัน ชัั้นเดียวกัน ห้องซ้ำกันไม่ได้
        queryset = Classroom.objects.filter(school_id=school_id, grade=grade, room=room)

        # ถ้าอัปเดตข้อมูล ให้ยกเว้น instance ปัจจุบัน
        if self.instance:
            queryset = queryset.exclude(id=self.instance.id)

        if queryset.exists():
            raise serializers.ValidationError(
                f"Classroom with grade '{grade}' and room '{room}' already exists in this school."
            )

        return data


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):
    classroom = ClassroomSerializer(read_only=True)
    classroom_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name', 'gender', 'classroom', 'classroom_id', 'created_at', 'updated_at']


class ClassroomDetailSerializer(serializers.ModelSerializer):
    school = SchoolSerializer(read_only=True)
    school_id = serializers.IntegerField(write_only=True)
    teachers = serializers.SerializerMethodField()
    students = StudentSerializer(source='student_set', many=True, read_only=True)

    class Meta:
        model = Classroom
        fields = ['id', 'grade', 'room', 'school', 'school_id', 'teachers', 'students', 'created_at', 'updated_at']

    def get_teachers(self, obj):
        teachers = Teacher.objects.filter(teacherclassroom__classroom=obj)
        return TeacherSerializer(teachers, many=True).data


class TeacherDetailSerializer(serializers.ModelSerializer):
    classrooms = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ['id', 'first_name', 'last_name', 'gender', 'classrooms', 'created_at', 'updated_at']

    def get_classrooms(self, obj):
        classrooms = Classroom.objects.filter(teacherclassroom__teacher=obj)
        return ClassroomSerializer(classrooms, many=True).data


class TeacherClassroomSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.IntegerField(write_only=True)
    classroom = ClassroomSerializer(read_only=True)
    classroom_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = TeacherClassroom
        fields = ['id', 'teacher', 'teacher_id', 'classroom', 'classroom_id', 'created_at', 'updated_at']