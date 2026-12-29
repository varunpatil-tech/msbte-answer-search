from django.db import models

class Question(models.Model):
    question = models.CharField(max_length=500)
    answer = models.TextField()
    subject = models.CharField(max_length=100)       # e.g., "JPR - Java Programming"
    subject_code = models.CharField(max_length=20)   # e.g., "20205"
    semester = models.CharField(max_length=20)       # e.g., "Sem 4"
    year = models.CharField(max_length=50)           # e.g., "Summer 2024"
    scheme = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:60]

    class Meta:
        ordering = ['-created_at']