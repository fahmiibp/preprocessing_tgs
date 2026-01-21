import pandas as pd
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
import matplotlib.pyplot as plt

# =========================
# 1. Load data
# =========================
datasets = pd.read_excel('penjualan_dataset.xlsx')

# Hapus kolom kosong/unnamed
datasets = datasets.drop(columns=[col for col in datasets.columns if 'Unnamed' in col])

# Hapus spasi di nama kolom
datasets.columns = datasets.columns.str.strip()

# =========================
# 2. Preprocessing Harga Produk
# =========================
datasets['Harga Produk'] = pd.to_numeric(datasets['Harga Produk'], errors='coerce')
datasets['Harga Produk'] = datasets['Harga Produk'].fillna(datasets['Harga Produk'].mean())

# =========================
# 3. Preprocessing Kategori (One-Hot Encoding)
# =========================
encoder = OneHotEncoder(sparse_output=False)
kategori_encoded = encoder.fit_transform(datasets[['Kategori Produk']])
kategori_df = pd.DataFrame(kategori_encoded, columns=encoder.get_feature_names_out(['Kategori Produk']))
datasets = pd.concat([datasets.drop('Kategori Produk', axis=1), kategori_df], axis=1)

# =========================
# 4. Preprocessing Popularitas (Target)
# =========================
label_encoder_target = LabelEncoder()
datasets['Tingkat Popularitas'] = label_encoder_target.fit_transform(datasets['Tingkat Popularitas'])

# =========================
# 5. Visualisasi Popularitas
# =========================
value_counts = datasets['Tingkat Popularitas'].value_counts()
ax = value_counts.plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title('Distribusi Tingkat Popularitas Produk')
plt.xlabel('Kategori')
plt.ylabel('Jumlah Produk')
for i, count in enumerate(value_counts):
    ax.text(i, count, str(count), ha='center', va='bottom')
plt.show()

# =========================
# 6. Simpan hasil
# =========================
datasets.to_csv('penjualan-dataset-jadi.csv', index=False)

datasets.info()
