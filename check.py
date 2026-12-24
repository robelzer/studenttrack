import sys
import flask
import sklearn
import django
print("Python      :", sys.version.split()[0])
print("Flask       :", flask.__version__)
print("Django      :", django.get_version())
print("scikit-learn:", sklearn.__version__)
print("Environment is ready!")
