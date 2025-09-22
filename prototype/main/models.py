from django.db import models

class Report(models.Model):
    village = models.CharField(max_length=100)
    mean_prob = models.FloatField()
    max_cases = models.FloatField()
    total_cases = models.FloatField()
    risk = models.CharField(max_length=10)  # Low/Medium/High
    lat = models.FloatField()
    lon = models.FloatField()

    def __str__(self):
        return self.village
