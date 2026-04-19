"""
Views untuk Simple LMS - Lab 05: Optimasi Database

File ini dibagi menjadi 3 bagian:

  BAGIAN 1 - Views dengan N+1 Problem
    Gunakan Django Silk (http://localhost:8000/silk/) untuk mengamati
    jumlah query yang dihasilkan oleh setiap endpoint.

  BAGIAN 2 - Views Teroptimasi (Referensi Solusi)
    Bandingkan jumlah query di Silk setelah mengakses endpoint ini.

  BAGIAN 3 - Statistik
    Contoh penggunaan aggregate() untuk kalkulasi di level database.

Petunjuk Lab:
  1. Jalankan python manage.py seed_data untuk mengisi data
  2. Akses endpoint BAGIAN 1, amati jumlah query di Silk
  3. Coba optimalkan sendiri sebelum melihat BAGIAN 2
  4. Bandingkan hasilnya
"""

from django.db.models import Avg, Count, Max, Min, Prefetch
from django.http import JsonResponse

from .models import Comment, Course, CourseContent, CourseMember

# course list
def course_list_baseline(request):
    courses = Course.objects.all()
    data = []

    for c in courses:
        data.append({
            'course': c.name,
            'teacher': c.teacher.username,
        })

    return JsonResponse({'data': data})

def course_list_optimized(request):
    courses = Course.objects.select_related('teacher').all()
    data = []

    for c in courses:
        data.append({
            'course': c.name,
            'teacher': c.teacher.username,
        })

    return JsonResponse({'data': data})

# course members
def course_members_baseline(request):
    courses = Course.objects.all()
    data = []

    for c in courses:
        member_count = CourseMember.objects.filter(course_id=c).count()

        data.append({
            'course': c.name,
            'member_count': member_count,
        })

    return JsonResponse({'data': data})

def course_members_optimized(request):
    courses = Course.objects.prefetch_related('coursemember_set').all()
    data = []

    for c in courses:
        data.append({
            'course': c.name,
            'member_count': c.coursemember_set.count(),
        })

    return JsonResponse({'data': data})

# course dashboard
def course_dashboard_baseline(request):
    courses = Course.objects.all()

    total = courses.count()
    prices = [c.price for c in courses]

    data = {
        'total': total,
        'max_price': max(prices) if prices else 0,
        'min_price': min(prices) if prices else 0,
        'avg_price': sum(prices) / len(prices) if prices else 0,
    }

    return JsonResponse(data)

def course_dashboard_optimized(request):
    stats = Course.objects.aggregate(
        total=Count('id'),
        max_price=Max('price'),
        min_price=Min('price'),
        avg_price=Avg('price'),
    )

    return JsonResponse(stats)

# bulk insert
def bulk_insert_baseline(request):
    from .models import CourseContent, Course

    course = Course.objects.first()

    for i in range(500):  # bisa 500 dulu biar ringan
        CourseContent.objects.create(
            name=f'Content {i}',
            course_id=course
        )

    return JsonResponse({'status': 'baseline insert done'})

def bulk_insert_optimized(request):
    from .models import CourseContent, Course

    course = Course.objects.first()

    contents = [
        CourseContent(name=f'Content {i}', course_id=course)
        for i in range(500)
    ]

    CourseContent.objects.bulk_create(contents, batch_size=250)

    return JsonResponse({'status': 'optimized insert done'})

# bulk update
def bulk_update_baseline(request):
    from .models import Course

    for c in Course.objects.all():
        c.price = c.price * 1.1
        c.save()

    return JsonResponse({'status': 'baseline update done'})

def bulk_update_optimized(request):
    from .models import Course
    from django.db.models import F

    Course.objects.all().update(price=F('price') * 1.1)

    return JsonResponse({'status': 'optimized update done'})