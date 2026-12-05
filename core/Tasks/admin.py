from django.contrib import admin
from .models import Task, Category, Tag, Reminder

# Register your models here.

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display= ('name','user', 'created_at')
    list_filter= ('user',)
    search_fields= ('name', 'user__email')
    ordering= ('name',)

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display= ('name', 'user')
    list_filter= ('user',)
    search_fields= ('name', 'user__email')
    ordering= ('name',)

class ReminderInline(admin.TabularInline):
    model= Reminder
    extra= 0

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display= ('title', 'user', 'category', 'status', 'priority', 'due_date')
    list_filter= ('user', 'category', 'status', 'priority')
    search_fields= ('title', 'user__email', 'description')
    ordering= ('-created_at',)
    readonly_fields= ('created_at', 'updated_at')
    inlines= (ReminderInline,)
    filter_horizontal= ('tag',)
    fieldsets= (
        ('TASK INFORMATION', {
            'fields': (
                'user', 'title', 'description', 'category', 'tag'
            )
        }),
        ('TASK SETTINGS', {
            'fields': (
                'status', 'priority', 'due_date'
            )
        }),
        ('TIMESTAMPS', {
            'fields': (
                'created_at', 'updated_at'
            )
        })
    )

@admin.register(Reminder)
class Reminder(admin.ModelAdmin):
    list_display= ('task', 'remind_at', 'is_sent')
    list_filter= ('is_sent',)
    search_fields= ('task__title', 'task__user__email')
    ordering= ('remind_at',)