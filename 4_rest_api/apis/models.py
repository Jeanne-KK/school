from django.db import models

# Create your models here.
class School(models.Model):
    full_name = models.CharField(max_length=100, verbose_name="ชื่อโรงเรียน")
    short_name = models.CharField(max_length=10, verbose_name="ชื่อโรงเรียนย่อ")

    # Address fields
    address_line1 = models.CharField(max_length=255, verbose_name="ที่อยู่")
    sub_district = models.CharField(max_length=100, verbose_name="ตำบล")
    district = models.CharField(max_length=100, verbose_name="อำเภอ")
    province = models.CharField(max_length=100, verbose_name="จังหวัด")
    postal_code = models.CharField(max_length=10, verbose_name="รหัสไปรษณีย์")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.full_name


class Classroom(models.Model):
    grade = models.CharField(max_length=10, verbose_name="ชั้นปี")
    room = models.CharField(max_length=10, verbose_name="ห้อง")
    school = models.ForeignKey(School, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['school', 'grade', 'room']
    
    def __str__(self):
        return f"{self.grade} {self.room}"

class Teacher(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="ชื่อ")
    last_name = models.CharField(max_length=100, verbose_name="นามสกุล")
    gender = models.CharField(max_length=10, verbose_name="เพศ")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Student(models.Model):
    first_name = models.CharField(max_length=100, verbose_name="ชื่อ")
    last_name = models.CharField(max_length=100, verbose_name="นามสกุล")
    gender = models.CharField(max_length=10, verbose_name="เพศ")
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class TeacherClassroom(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.teacher} {self.classroom}"

