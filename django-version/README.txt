StudentTrack — Django Version
Stages 2–5 (Day 2, Day 3, Day 4)

Created on Day 2 with:
  django-admin startproject config .
  python manage.py startapp tracker

Files/folders to be added on Day 2:
  config/
    settings.py       — INSTALLED_APPS, DATABASES, STATICFILES
    urls.py           — URL routing
  tracker/
    models.py         — Student model (Django ORM)
    views.py          — page views
    forms.py          — ModelForm for Student
    admin.py          — register Student for admin UI
    templates/
      tracker/
        index.html    — server-rendered page
  manage.py           — Django CLI entry point

Files to be added on Day 3:
  tracker/api.py      — Django REST Framework viewsets/serializers
  tracker/serializers.py
  (auth: built-in django.contrib.auth + CSRF middleware)

Files to be added on Day 4:
  mlcore.py           — IDENTICAL ML module (shared with Flask)
  tracker/management/commands/train_model.py  — `manage.py train_model`
  tracker/tests.py    — Django test runner tests
  model.joblib        — trained model (generated, not hand-written)