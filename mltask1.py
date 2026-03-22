import pandas as pd
from sklearn import preprocessing
from sklearn.impute import SimpleImputer
import numpy as np

df = pd.read_csv(r"C:\Users\Zedan Amer\OneDrive - Computer and Information Technology (Menofia University)\Desktop\New folder\Global_Cybersecurity_Threats_2015-2024.csv")

label_encoder = preprocessing.LabelEncoder()
encoder = label_encoder.fit_transform(df['Attack Type'])


df.insert(loc= df.columns.get_loc('Attack Type'), column='Attack_Type', value=encoder)
print(df)

df=df.drop('Attack Type',axis=1)
print(df)

print(df.isnull().sum())
print(df.isnull().mean() * 100)
#الميسينج حوالى %1
#هشتغل على ال mean

imputer = SimpleImputer(missing_values=np.nan, strategy='mean')

df = imputer.fit_transform(df[['Incident Resolution Time (in Hours)']])

print(df)