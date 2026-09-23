import pandas as pd
import sys
sys.path.append(".")
from src.cleaning import clean_attempts


def test_дедупликация():
    data = pd.DataFrame({
        "attempt_id": [1, 1],
        "student_id": [100, 100],
        "time_sec": [100, 100],
        "ts": ["02.04.2026 10:00:00", "2026-04-02 10:00:00"]})

    result = clean_attempts(data)
    assert len(result) == 1

def test_дата():
    data = pd.DataFrame({"ts": ["02.04.2026 10:00:00"],
                        "attempt_id": [1],
                         "time_sec": [100]})
    result = clean_attempts(data)
    assert result["ts"].iloc[0] == pd.Timestamp("2026-04-02 10:00:00")
