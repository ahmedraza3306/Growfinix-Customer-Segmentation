# Customer Segmentation using K-Means Clustering

## Project Overview

This project performs customer segmentation using the K-Means Clustering algorithm on the Mall Customers dataset. The objective is to group customers based on their Annual Income and Spending Score to help businesses understand customer behavior and create targeted marketing strategies.

## Dataset

The dataset used in this project is the Mall Customers Dataset obtained from Kaggle.

### Dataset Features

* CustomerID
* Gender
* Age
* Annual Income (k$)
* Spending Score (1-100)

## Objectives

* Perform exploratory data analysis (EDA)
* Visualize customer characteristics
* Apply the Elbow Method to determine the optimal number of clusters
* Perform customer segmentation using K-Means Clustering
* Visualize the resulting customer groups

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* VS Code

## Project Structure

task2/

├── data/

│ └── Mall_Customers.csv

├── src/

│ ├── main.py

│ ├── visualization.py

│ └── kmeans.py

├── outputs/

│ ├── plots/

│ └── models/

├── requirements.txt

└── README.md

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Navigate to the project folder

```bash
cd task2
```

3. Install required packages

```bash
pip install pandas numpy matplotlib scikit-learn seaborn
```

## Running the Project

### Data Analysis

```bash
python src/main.py
```

### Data Visualization

```bash
python src/visualization.py
```

### K-Means Clustering

```bash
python src/kmeans.py
```

## Methodology

### 1. Data Preprocessing

* Loaded dataset using Pandas
* Checked dataset structure
* Verified missing values
* Generated statistical summaries

### 2. Exploratory Data Analysis

* Visualized customer age distribution
* Examined income and spending patterns

### 3. Elbow Method

The Elbow Method was used to identify the optimal number of clusters by analyzing the Within-Cluster Sum of Squares (WCSS).

### 4. K-Means Clustering

K-Means clustering was applied using Annual Income and Spending Score as segmentation features.

## Cluster Interpretation

### Cluster 1 – Premium Customers

* High Income
* High Spending Score

### Cluster 2 – Careful Customers

* High Income
* Low Spending Score

### Cluster 3 – Impulsive Customers

* Low Income
* High Spending Score

### Cluster 4 – Budget Customers

* Low Income
* Low Spending Score

### Cluster 5 – Average Customers

* Moderate Income
* Moderate Spending Score

## Results

The project successfully segmented customers into distinct groups based on spending behavior and income levels. These insights can assist businesses in designing personalized marketing campaigns and improving customer engagement.

## Future Improvements

* Use additional customer features such as Age and Gender
* Compare clustering algorithms
* Build an interactive dashboard
* Deploy the model as a web application

## Author

Deputy Ahmed Raza

B.Tech Student | Data Science & Machine Learning Enthusiast
