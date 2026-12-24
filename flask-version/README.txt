StudentTrack — Flask Version
Stages 2–5 (Day 2, Day 3, Day 4)

Files to be added on Day 2:
  app.py              — Flask application (routes, templates, SQLAlchemy)
  models.py           — SQLAlchemy models (Student, User)
  templates/
    index.html        — server-rendered page
    login.html        — login form
  static/
    style.css         — IDENTICAL to static-version/style.css
    app.js            — IDENTICAL to static-version/script.js (renamed)

Files to be added on Day 3:
  api.py              — JSON REST routes
  auth.py             — session login, password hashing

Files to be added on Day 4:
  mlcore.py           — IDENTICAL ML module (shared with Django)
  train.py            — `flask train` custom command
  tests/              — pytest files
  model.joblib        — trained model (generated, not hand-written)