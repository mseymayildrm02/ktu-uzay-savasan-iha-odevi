import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('temel_gorev1_gnss_verisi.csv')

ham_hata = np.sqrt((df['true_x_m'] - df['gnss_x_m'])**2 + (df['true_y_m'] - df['gnss_y_m'])**2).mean() #öklid mesafesi alındı mean ile ort. alındı

temiz_df = df.copy() #bağımsız kopya için kullandık

son_gecerli_idx = temiz_df['gnss_x_m'].first_valid_index()
son_x = temiz_df.loc[son_gecerli_idx, 'gnss_x_m'] #son geçerli nokta tutuluyor
son_y = temiz_df.loc[son_gecerli_idx, 'gnss_y_m']

ESIK_MESAFE = 30.0 #tek adımda en fazla 30metre sıçrama kabul edildi
elenen_sayisi = 0

for i in range(son_gecerli_idx + 1, len(temiz_df)):
    x = temiz_df.loc[i, 'gnss_x_m']
    y = temiz_df.loc[i, 'gnss_y_m']
    
    if pd.isna(x) or pd.isna(y): #boş değerleri tarar
        continue #boş değerleri atla (nan ları)
        
    mesafe = np.sqrt((x - son_x)**2 + (y - son_y)**2) #mevcutla son nkota arası öklidi hesaplar
    
    if mesafe > ESIK_MESAFE:
        temiz_df.loc[i, ['gnss_x_m', 'gnss_y_m']] = np.nan
        elenen_sayisi += 1 # 30 m den fazlaysa işte sıçrama kabul ediliyor
    else:
        son_gecerli_idx = i #geçerli olan indeks güncellenir
        son_x, son_y = x, y # bir sonraki noktanın referans noktası

temiz_df['gnss_x_m'] = temiz_df['gnss_x_m'].interpolate(method='linear').bfill().ffill()#uç noktalardaki boşlukları doldurmak için bfill ve ffill kulladnık
temiz_df['gnss_y_m'] = temiz_df['gnss_y_m'].interpolate(method='linear').bfill().ffill()


temiz_hata = np.sqrt((temiz_df['true_x_m'] - temiz_df['gnss_x_m'])**2 +  #boşlukları doldurulmus yeni verilerle öklid alındı ve ort hesapnadı
                      (temiz_df['true_y_m'] - temiz_df['gnss_y_m'])**2).mean()

print(f"Elenen sıçrama sayısı: {elenen_sayisi}")
print(f"Temizleme Öncesi Ortalama Konum Hatası: {ham_hata:.2f} m")
print(f"Temizleme Sonrası Ortalama Konum Hatası: {temiz_hata:.2f} m")


plt.figure(figsize=(10, 6))
plt.plot(df['true_x_m'], df['true_y_m'], 'g-', linewidth=2.5, label='Gerçek Rota (True)')
plt.plot(df['gnss_x_m'], df['gnss_y_m'], 'r--o', alpha=0.4, markersize=4, label='Ham GNSS Verisi')
plt.plot(temiz_df['gnss_x_m'], temiz_df['gnss_y_m'], 'b-', linewidth=2, label='Temizlenmiş Rota')


bilgi_metni = (
    f"Elenen Sıçrama: {elenen_sayisi} adet\n"
    f"Önceki Ort. Hata: {ham_hata:.2f} m\n"
    f"Sonraki Ort. Hata: {temiz_hata:.2f} m"
)
plt.text(
    0.02, 0.95, bilgi_metni,
    transform=plt.gca().transAxes,
    fontsize=10,
    verticalalignment='top',
    bbox=dict(boxstyle='round,pad=0.5', facecolor='lightyellow', edgecolor='gray', alpha=0.9)
)

plt.title('Görev 1: GNSS Konum Verisi Temizleme ve İnterpolasyon')
plt.xlabel('X Konumu (m)')
plt.ylabel('Y Konumu (m)')
plt.legend(loc='upper right') #texti sağ üst köşeye aldık
plt.grid(True)
plt.tight_layout()
plt.show()