import csv
from django.core.management.base import BaseCommand
from answers.models import Question


class Command(BaseCommand):
    help = 'Import questions from a CSV file'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to the CSV file')

    def handle(self, *args, **options):
        csv_path = options['csv_file']
        imported = 0
        skipped = 0

        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    # Check for duplicates — same question + same year
                    if Question.objects.filter(
                        question=row['question'].strip(),
                        year=row['year'].strip()
                    ).exists():
                        skipped += 1
                        continue

                    Question.objects.create(
                        question=row['question'].strip(),
                        answer=row['answer'].strip(),
                        subject=row['subject'].strip(),
                        subject_code=row['subject_code'].strip(),
                        semester=row['semester'].strip(),
                        year=row['year'].strip(),
                        scheme=row['scheme'].strip(),
                    )
                    imported += 1
                except Exception as e:
                    self.stderr.write(f"Error importing row: {row}\n{e}")
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f'Imported {imported} questions, skipped {skipped}'))