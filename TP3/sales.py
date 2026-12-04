from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent
df = pd.read_csv(DATA / "sales.csv")
print(df)