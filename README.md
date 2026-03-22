# 📊 Data Analysis on Global Cybersecurity Threats (2015–2024)

## 📌 Project Overview

This project performs basic data preprocessing and analysis on a cybersecurity dataset covering global threats from 2015 to 2024.

The main goal is to clean the dataset, handle missing values, and encode categorical features to make the data ready for further analysis or machine learning.

---

## 🧰 Technologies Used

* Python 🐍
* Pandas
* NumPy
* Scikit-learn

---

## 📂 Dataset

The dataset used:
**Global Cybersecurity Threats (2015–2024)**

> Note: The dataset is not uploaded due to size limitations. You can download it from Kaggle.

---

## ⚙️ Data Preprocessing Steps

### 1. Encoding Categorical Data

* The column **"Attack Type"** was encoded using **Label Encoding**
* A new column **"Attack_Type"** was created
* The original column was removed

---

### 2. Handling Missing Values

* Checked missing values using:

  * `.isnull().sum()`
  * `.isnull().mean() * 100`
* Missing data was approximately **1%**
* Applied **Mean Imputation** on:

  * `Incident Resolution Time (in Hours)`

---

## 🧪 Code Highlights

```python
label_encoder = preprocessing.LabelEncoder()
encoder = label_encoder.fit_transform(df['Attack Type'])

df.insert(loc=df.columns.get_loc('Attack Type'),
          column='Attack_Type',
          value=encoder)

df = df.drop('Attack Type', axis=1)

imputer = SimpleImputer(missing_values=np.nan, strategy='mean')
df = imputer.fit_transform(df[['Incident Resolution Time (in Hours)']])
```

---

## 📈 Output

* Cleaned dataset
* Encoded categorical data
* Missing values handled

---

## 🚀 Future Improvements

* Apply visualization (Matplotlib / Seaborn)
* Build machine learning model
* Perform deeper statistical analysis

---

## 👩‍💻 Author

*   menna zidan
