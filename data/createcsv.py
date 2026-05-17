import sys
import os

# get absolute path of project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# add backend to path
sys.path.append(os.path.join(BASE_DIR, "backend"))

import pandas as pd
from app.tools.db_tool import execute_query

df = pd.DataFrame(execute_query("SELECT * FROM sales LIMIT 50000"))
df.to_csv("sales.csv", index=False)

print("✅ CSV created successfully!")