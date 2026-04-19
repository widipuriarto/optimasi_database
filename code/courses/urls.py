from django.urls import path

from . import views

urlpatterns = [
    # Course List
    path('lab/course-list/baseline/', views.course_list_baseline, name='course_list_baseline'),
    path('lab/course-list/optimized/', views.course_list_optimized, name='course_list_optimized'),

    # Course Members
    path('lab/course-members/baseline/', views.course_members_baseline, name='course_members_baseline'),
    path('lab/course-members/optimized/', views.course_members_optimized, name='course_members_optimized'),

    # Course Dashboard
    path('lab/course-dashboard/baseline/', views.course_dashboard_baseline, name='course_dashboard_baseline'),
    path('lab/course-dashboard/optimized/', views.course_dashboard_optimized, name='course_dashboard_optimized'),

    # Bulk Insert
    path('lab/bulk-insert/baseline/', views.bulk_insert_baseline, name='bulk_insert_baseline'),
    path('lab/bulk-insert/optimized/', views.bulk_insert_optimized, name='bulk_insert_optimized'),

    # Bulk Update
    path('lab/bulk-update/baseline/', views.bulk_update_baseline, name='bulk_update_baseline'),
    path('lab/bulk-update/optimized/', views.bulk_update_optimized, name='bulk_update_optimized'),
]
