# Data Preprocessing: Feature Scaling (Standardization)

This project tackles the "Scale Problem" in Machine Learning datasets. When features in a dataset have drastically different ranges (e.g., Age ranging from 20-60, and Salary ranging from 50,000-150,000), ML algorithms can become biased towards the larger numbers, assuming they are more important.

## 🚀 Overview
To prevent larger numbers from dominating the mathematical calculations (especially in distance-based algorithms like KNN or SVM, and gradient descent-based neural networks), I implemented **Feature Scaling**. 

## 🛠️ Technologies Used
- **Python**
- **Pandas** (For dataset creation and visualization)
- **Scikit-Learn** (`StandardScaler` for applying Z-score normalization)

## 🧠 Core Concept: Standardization
I used `StandardScaler` to standardize the features by removing the mean and scaling to unit variance. 
- The formula used under the hood is: $z = (x - u) / s$ (where $u$ is the mean and $s$ is the standard deviation).
- **Result:** All features are squashed into a similar numerical range (typically between -3 and +3). The proportional distance between the data points is perfectly preserved, but the AI is no longer mathematically confused by massive numbers.

---
*Developed to understand how to prepare robust data for complex machine learning algorithms.*