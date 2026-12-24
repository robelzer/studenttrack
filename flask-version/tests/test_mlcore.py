import os
import sys
 
import joblib
 
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
 
import mlcore  # noqa: E402
 
 
def test_train_and_rank(tmp_path):
    path = str(tmp_path / "model.pkl")
    accuracy = mlcore.train_and_save(path)
    assert accuracy > 0.7
    model = joblib.load(path)
    strong = model.predict_proba([[25, 95, 90]])[0][1]
    weak = model.predict_proba([[1, 45, 25]])[0][1]
    assert strong > weak
