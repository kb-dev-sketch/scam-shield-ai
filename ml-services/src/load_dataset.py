import pandas as pd

# Load dataset
df = pd.read_csv("dataset/scam_messages.csv")



# Check missing values
print ("Missing values:")
print(df.isnull().sum())

# check for duplicates rows
print("Duplicate rows:")
print(df.duplicated().sum())

# check label distribution 
print("Label distribution :")
print(df['label'].value_counts())

# check dataset shape
print("Dataset shape :")
print(df.shape)