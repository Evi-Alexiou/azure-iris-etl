import pandas as pd
from azure.storage.blob import BlobServiceClient

# 1️⃣ Load public dataset (Iris dataset)
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(url)

# 2️⃣ Clean data: remove missing values and duplicates
df = df.dropna().drop_duplicates()

# 3️⃣ Save cleaned CSV locally
df.to_csv("iris_clean.csv", index=False)
print("✅ CSV cleaned and saved locally")

# 4️⃣ Azure Blob Storage connection string placeholder
# Replace the string below with your real connection string locally
connection_string = "your_real_connection_string_here"

# 5️⃣ Connect to Azure Blob Storage
blob_service_client = BlobServiceClient.from_connection_string(connection_string)
container_client = blob_service_client.get_container_client("raw-data")

# 6️⃣ Upload the cleaned CSV to Azure Blob
with open("iris_clean.csv", "rb") as data:
    container_client.upload_blob("iris_clean.csv", data, overwrite=True)

print("☁️ File uploaded successfully to Azure Blob!")
