import csv
from django.core.management.base import BaseCommand
from hw1.models import Phone

class Command(BaseCommand):
    help = 'Import phones from CSV file'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str, help='Path to the CSV file (e.g., phones.csv)')

    def handle(self, *args, **options):
        csv_file_path = options['csv_file']
        try:
            with open(csv_file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=';')  # Добавлен delimiter=';' для разделителя ';'
                for row in reader:
                    Phone.objects.create(
                        name=row['name'],
                        price=row['price'],
                        image=row['image'],
                        release_date=row['release_date'],
                        lte_exists=row['lte_exists'].lower() == 'true'  # Преобразование в bool
                    )
            self.stdout.write(self.style.SUCCESS('Successfully imported phones from CSV'))
        except FileNotFoundError:
            self.stdout.write(self.style.ERROR(f'File {csv_file_path} not found'))
        except KeyError as e:
            self.stdout.write(self.style.ERROR(f'Missing column in CSV: {str(e)}. Check CSV headers.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error importing data: {str(e)}'))
