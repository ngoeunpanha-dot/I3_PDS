from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent
df = pd.read_csv(DATA / "students.csv")
print(df)