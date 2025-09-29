#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# In[11]:


# Load dataset
file_path = "C:\\Users\\Satish pakalapati\\OneDrive\\Desktop\\The_Cancer_data_1500_V2.csv" # Update with correct path if needed
file = pd.read_csv(file_path)


# In[12]:


file.head()


# In[13]:


file.shape
file[2:5]


# In[16]:


nulls=file.isnull().sum()
nulls


# In[25]:


file.describe()


# In[17]:


# Step 1: Data Preprocessing
X = file.drop(columns=["Diagnosis"])  # Features
y = file["Diagnosis"]  # Target variable


# In[18]:


# Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


# In[19]:


# Normalize numerical features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)


# In[20]:


#  Train Random Forest Model
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)


# In[21]:


#  Evaluate Model
y_pred = rf_model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)
class_report = classification_report(y_test, y_pred)


# In[22]:


# Print Evaluation Metrics
print(f"Model Accuracy: {accuracy * 100:.2f}%\n")
print("Confusion Matrix:\n", conf_matrix)
print("\nClassification Report:\n", class_report)


# In[26]:


# Visualization

# Confusion Matrix Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(conf_matrix, annot=True, fmt="d", cmap="Blues", xticklabels=["No Cancer", "Cancer"], yticklabels=["No Cancer", "Cancer"])
plt.xlabel("Predicted Label")
plt.ylabel("True Label")
plt.title("Confusion Matrix")
plt.show()


# In[28]:


# Feature Importance Plot
feature_importance = rf_model.feature_importances_
features = X.columns

plt.figure(figsize=(8, 5))
sns.barplot(x=feature_importance, y=features)
plt.xlabel("Feature Importance")
plt.ylabel("Features")
plt.title("Feature Importance in Cancer Prediction")
plt.show()


# In[30]:





# In[ ]:




