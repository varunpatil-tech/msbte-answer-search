from django.contrib import admin
from .models import Question

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question', 'subject', 'semester', 'year']
    list_filter = ['subject', 'semester', 'year']
    search_fields = ['question', 'answer']