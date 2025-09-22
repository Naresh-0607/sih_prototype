from django.shortcuts import render
from .models import Report
import os, joblib
from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum

# Load ML model once
MODEL_PATH = os.path.join(settings.BASE_DIR, 'main', 'model_intg.pkl')
if os.path.exists(MODEL_PATH):
    model = joblib.load(MODEL_PATH)
else:
    model = None  # fallback if model file not found

# Function to predict risk using ML model
def predict_risk(features):
    if model:
        try:
            # Use predict_proba if model supports it
            return round(model.predict_proba([features])[0][1], 2)
        except Exception:
            return None
    return None

@login_required
def high_risk(request):
    # Fetch all High-risk villages
    high_risk_villages = Report.objects.filter(risk__iexact='High')

    # Print to console
    if high_risk_villages.exists():
        print("High-risk villages:")
        for report in high_risk_villages:
            print(f"- {report.village} | Max Cases: {report.max_cases}, Total Cases: {report.total_cases}")
    else:
        print("No High-risk villages found")

    # Optionally, send data to template to display on webpage
    context = {
        'high_risk_villages': high_risk_villages
    }

    return render(request, 'main/high_risk.html', context)

@login_required
def dashboard(request):
    reports = Report.objects.all()

    # Prepare report data with predicted risk
    report_list = []
    for r in reports:
        features = [r.mean_prob, r.max_cases, r.total_cases]  # model features
        prediction = predict_risk(features)
        report_list.append({
            'village': r.village,
            'mean_prob': r.mean_prob,
            'max_cases': r.max_cases,
            'total_cases': r.total_cases,
            'risk': r.risk,
            'lat': r.lat,
            'lon': r.lon,
        })

    # --- Pie Chart: Risk distribution ---
    risk_qs = reports.values('risk').annotate(count=Count('id'))
    risk_labels = [r['risk'] for r in risk_qs]
    risk_counts = [r['count'] for r in risk_qs]

    # --- Bar Chart: Total cases per village ---
    village_qs = reports.values('village').annotate(total_cases_sum=Sum('total_cases'))
    village_labels = [v['village'] for v in village_qs]
    village_cases = [v['total_cases_sum'] for v in village_qs]

    context = {
        'reports': report_list,
        'risk_labels': risk_labels,
        'risk_counts': risk_counts,
        'village_labels': village_labels,
        'village_cases': village_cases,
    }
    return render(request, 'main/dashboard.html', context)
