from extract import extract
from transform import transform
from load import load

# Extract
df = extract()

# Transform
df = transform(df)

# Load
load(df)