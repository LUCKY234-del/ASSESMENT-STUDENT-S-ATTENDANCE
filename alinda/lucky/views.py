from django.shortcuts import render,redirect
from lucky.models import Student

def studentPage(request):   # use lowercase to match urls.py
    if request.method == "POST":
        form_data = request.POST
        s_name=form_data.get("name")
        s_student_id=form_data.get("student_id")
        s_is_present=form_data.get("is_present")
        s_date=form_data.get("date")

        new_entry = Student()
        new_entry.name = s_name
        new_entry.student_id = s_student_id
        new_entry.is_present = s_is_present
        new_entry.date = s_date
        new_entry.save()
        return redirect ('list/')
    return render(request, 'index.html')

    # always fetch students for both GET and POST
    students = Student.objects.all()
    return render(request, "index.html", {"students": students})

def listPage(request):
    all_students = Student.objects.all()
    context = {
        "all_student_details":all_students
    }
    return render(request, 'list.html',context)

def deleteStudent(request, student_id):
    student = Student(id=student_id)
    if request.method == "POST":
        student.delete()
        return redirect('list')  # Redirect to the student list page after deletion
    return render(request, 'delete.html', {'student': student})

def viewPage(request, student_id):
    selected = Student.objects.get(id=student_id)
    if request.method == "POST":
        selected.name = request.POST.get("name")
        selected.student_id = request.POST.get("student_id")
        selected.is_present = request.POST.get("is_present") == "True"
        selected.date = request.POST.get("date")
        selected.save()
    context = {"selected": selected}
    return render(request, "view.html", context)