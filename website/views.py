from django.shortcuts import render
from .models import Course
from django.db.models import Q

def search(request):
    courses = Course.objects.all()
    search_course = request.GET.get('search', '')
    if search_course:
        courses = courses.filter(
            Q(name__icontains=search_course) |
            Q(lesson__icontains=search_course) |
            Q(length__icontains=search_course) |
            Q(teacher__icontains=search_course) |
            Q(cost__icontains=search_course)
        )
    return render(request, "index.html", {"courses": courses, "search_course": search_course})

def advanced_search(request):
    courses = Course.objects.all()
    name_query = request.GET.get('name', '')
    lesson_query = request.GET.get('lesson', '')
    teacher_query = request.GET.get('teacher', '')
    min_duration = request.GET.get('min_duration', '')
    max_duration = request.GET.get('max_duration', '')
    min_cost = request.GET.get('min_cost', '')
    max_cost = request.GET.get('max_cost', '')

    if name_query:
        courses = Course.objects.filter(name__icontains=name_query)
    if lesson_query:
        courses = Course.objects.filter(lesson__icontains=lesson_query)
    if teacher_query:
        courses = Course.objects.filter(teacher__icontains=teacher_query)
    if min_duration:
        courses = Course.objects.filter(length__gte=min_duration)
    if max_duration:
        courses = Course.objects.filter(length__lte=max_duration)
    if min_cost:
        courses = Course.objects.filter(cost__gte=min_cost)
    if max_cost:
        courses = Course.objects.filter(cost__lte=max_cost)


    context = {
        'courses': courses,
        'name_query': name_query,
        'lesson_query': lesson_query,
        'teacher_query': teacher_query,
        'min_duration': min_duration,
        'max_duration': max_duration,
        'min_cost': min_cost,
        'max_cost': max_cost
    }
    return render(request, 'advanced_search.html', context)