from django.shortcuts import render, get_object_or_404
from .models import Question


def search_view(request):
    query = request.GET.get('q', '').strip()
    subject_filter = request.GET.get('subject', '').strip()
    semester_filter = request.GET.get('semester', '').strip()
    year_filter = request.GET.get('year', '').strip()

    results = Question.objects.all()

    if query:
        # Split query into words — question first, answer fallback
        words = query.split()

        question_matches = results
        for word in words:
            question_matches = question_matches.filter(question__icontains=word)

        if question_matches.exists():
            results = question_matches
        else:
            answer_matches = results
            for word in words:
                answer_matches = answer_matches.filter(answer__icontains=word)
            results = answer_matches

    if subject_filter:
        results = results.filter(subject=subject_filter)
    if semester_filter:
        results = results.filter(semester=semester_filter)
    if year_filter:
        results = results.filter(year=year_filter)

    results = results.distinct().order_by('-year')

    subjects = Question.objects.values_list('subject', flat=True).distinct().order_by('subject')
    semesters = Question.objects.values_list('semester', flat=True).distinct().order_by('semester')
    years = Question.objects.values_list('year', flat=True).distinct().order_by('-year')

    has_filter = bool(query or subject_filter or semester_filter or year_filter)

    context = {
        'query': query,
        'subject_filter': subject_filter,
        'semester_filter': semester_filter,
        'year_filter': year_filter,
        'subjects': subjects,
        'semesters': semesters,
        'years': years,
        'results': results,
        'total': results.count() if has_filter else 0,
        'total_questions': Question.objects.count(),
        'total_subjects': Question.objects.values('subject').distinct().count(),
        'total_years': Question.objects.values('year').distinct().count(),
    }
    return render(request, 'answers/search.html', context)


def detail_view(request, pk):
    question = get_object_or_404(Question, pk=pk)
    context = {
        'question': question,
    }
    return render(request, 'answers/detail.html', context)