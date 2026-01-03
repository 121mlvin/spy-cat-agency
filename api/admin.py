from django.contrib import admin
from .models import SpyCat, Mission, Target


@admin.register(SpyCat)
class SpyCatAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'breed', 'years_of_experience', 'salary']
    search_fields = ['name', 'breed']
    list_filter = ['breed']


class TargetInline(admin.TabularInline):
    model = Target
    extra = 1


@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ['id', 'cat', 'complete', 'created_at']
    list_filter = ['complete']
    inlines = [TargetInline]


@admin.register(Target)
class TargetAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'country', 'mission', 'complete']
    list_filter = ['complete', 'country']
    search_fields = ['name', 'country']