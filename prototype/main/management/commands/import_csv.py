import csv
from django.core.management.base import BaseCommand
from main.models import Report  # your model


class Command(BaseCommand):
    help = "Import CSV data into Report model without deleting existing data"

    def add_arguments(self, parser):
        parser.add_argument("csv_file", type=str, help="Path to the CSV file")

    def handle(self, *args, **kwargs):
        csv_file = kwargs["csv_file"]

        with open(csv_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Avoid duplicates based on village name
                obj, created = Report.objects.get_or_create(
                    village=row["Village"],
                    defaults={
                        "mean_prob": float(row["Mean Prob"]),
                        "max_cases": float(row["Max Cases"]),
                        "total_cases": float(row["Total Cases"]),
                        "risk": row["Risk"],
                        "lat": float(row["Latitude"]),
                        "lon": float(row["Longitude"]),
                    },
                )
                if created:
                    self.stdout.write(self.style.SUCCESS(f"Added {row['Village']}"))
                else:
                    self.stdout.write(self.style.WARNING(f"Skipped duplicate {row['Village']}"))

        self.stdout.write(self.style.SUCCESS("CSV data import finished ✅"))
