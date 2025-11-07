# ☁️ Azure ETL Mini Project – Iris Dataset

## Overview

This is a **cloud-based ETL mini-project** demonstrating a complete data pipeline workflow using **Python** and **Microsoft Azure Blob Storage**.  

The workflow includes:

1. **Data Extraction** – Download a public Iris dataset (CSV) from an online source.  
2. **Data Transformation** – Clean and process the dataset using Python (`pandas`).  
3. **Data Loading** – Upload the cleaned dataset to an **Azure Blob Storage** container.  

This project illustrates **best practices in data engineering, cloud integration, and reproducible workflows**, suitable for professional portfolios and GitHub sharing.

---

## Technologies & Tools Used

- **Python**:  
  - `pandas` for data manipulation and cleaning  
  - `azure-storage-blob` for interacting with Azure Blob Storage  

- **Microsoft Azure**:  
  - Storage Account  
  - Blob Container  

- **CSV**: Standard format for storing raw and cleaned data  

---

## Project Workflow

### 1. Extract

- Load the Iris dataset from a public URL (`https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv`).  

### 2. Transform

- Remove missing values (`NaN`)  
- Drop duplicate rows  
- Save the cleaned CSV locally as `iris_clean.csv`  

### 3. Load

- Connect to Azure Blob Storage using a connection string (placeholder for security)  
- Upload the cleaned CSV file to a Blob Container (`raw-data`)  

---

## Security Considerations

- **No sensitive data or credentials** are included in the repository.  
- The Azure connection string in the script is **replaced with a placeholder** for safe GitHub sharing.  
- Users running the script locally must provide their **own credentials** securely, e.g., via an environment variable or local configuration file.  

---

## Skills Demonstrated

This mini-project highlights the following skills:

- **Python Programming**: Reading, cleaning, and saving CSV datasets  
- **ETL Processes**: Implementing a simple extract, transform, load workflow  
- **Cloud Integration**: Uploading data securely to Azure Blob Storage  
- **Data Management**: Handling missing values and duplicate data  
- **Professional Practices**: Secure credential handling, modular and reusable code, GitHub-ready documentation  

