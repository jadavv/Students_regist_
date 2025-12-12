from django.shortcuts import get_object_or_404, redirect, render

# Create your views here.
from django.shortcuts import render
from .models import Student

def student_form(request):
    message = ""

    if request.method == "POST":
        name = request.POST.get("name")
        mobile = request.POST.get("mobile")
        education = request.POST.get("education")
        technology = request.POST.get("technology")
        address = request.POST.get("address")

        Student.objects.create(
            name=name,
            mobile=mobile,
            education=education,
            technology=technology,
            address=address
        )

        message = "Form submitted successfully!"

    return render(request, "student_form.html", {"message": message})


def read(request):
    data = Student.objects.all()
    return render(request, "read.html", {"data": data})


def update(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == "POST":
        student.name = request.POST.get("name")
        student.mobile = request.POST.get("mobile")
        student.education = request.POST.get("education")
        student.technology = ",".join(request.POST.getlist("technology"))
        student.address = request.POST.get("address")
        student.save()
        return redirect("read")

    tech_list = student.technology.split(",")

    return render(request, "update.html", {"student": student, "tech_list": tech_list})


# DELETE
def delete(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect("read")