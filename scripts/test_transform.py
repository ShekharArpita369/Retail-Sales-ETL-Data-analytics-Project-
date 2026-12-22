from extract import extract
from transform import transform

df = extract()

df = transform(df)

print("\nFirst 5 Rows After Transformation:")
print(df.head())

print("\nUpdated Shape:")
print(df.shape)