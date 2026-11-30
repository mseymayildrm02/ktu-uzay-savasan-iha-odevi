import numpy as np
import matplotlib.pyplot as plt


dt = 0.1
drone_x, drone_y = 0.0, 0.0
drone_hiz = 8.0


yaricap = 30.0
aci = 0.0
acisal_hiz = 0.35  # Hedef hızı = yarıçap * açısal hız v =w.r

hedef_x = yaricap * np.cos(aci)
hedef_y = yaricap * np.sin(aci)

drone_yol_x, drone_yol_y = [drone_x], [drone_y]
hedef_yol_x, hedef_yol_y = [hedef_x], [hedef_y]
sure = 0.0
sinir_ihlali = False

while sure < 60.0:
    sure += dt
    
    aci += acisal_hiz * dt   #dairesel yol izleyeceği için cos ve sin kullandık
    hedef_x = yaricap * np.cos(aci)
    hedef_y = yaricap * np.sin(aci)

   
    dx = hedef_x - drone_x
    dy = hedef_y - drone_y
    mesafe = np.sqrt(dx**2 + dy**2)

    if mesafe <= 1.0:  #(1 metre altı)
        print(f"VURUS GERCEKLESTİ! Gecen sure: {sure:.2f} sn")
        break

   
    drone_x += (dx / mesafe) * drone_hiz * dt  #sabit hızla artarak hedefe hareket eder
    drone_y += (dy / mesafe) * drone_hiz * dt

    drone_yol_x.append(drone_x)
    drone_yol_y.append(drone_y)
    hedef_yol_x.append(hedef_x)
    hedef_yol_y.append(hedef_y)

    if abs(drone_x) > 50 or abs(drone_y) > 50:
        if not sinir_ihlali:
            print(f"SINIR İHLALİ! ({sure:.2f}. saniye)")
            sinir_ihlali = True

plt.figure(figsize=(8, 8)) #genişlik ve yükseklliği 8 e 8 
plt.plot([-50, 50, 50, -50, -50], [-50, -50, 50, 50, -50], 'k--', label='Saha Sınırı (100x100m)')
plt.plot(hedef_yol_x, hedef_yol_y, 'g--', label='Hedef Rotası (Dairesel)')
plt.plot(drone_yol_x, drone_yol_y, 'b-', label='Drone Rotası')
plt.scatter(0, 0, color='blue', s=70, label='Drone Başlangıç')
plt.scatter(drone_x, drone_y, color='red', marker='*', s=220, label=f'Vuruş ({sure:.1f} sn)')

plt.xlim(-60, 60) #50m seçmiştik fakat daha rahat görmek için grafiği 60m seçtik
plt.ylim(-60, 60)
plt.title('Görev 3: Dairesel Hedef Yakalama ve Sınır Kontrolü')
plt.xlabel('X Ekseni (m)')
plt.ylabel('Y Ekseni (m)')
plt.legend(loc='upper right')
plt.grid(True)
plt.gca().set_aspect('equal') #gca x ve y yi eşit ölçekli yapae
plt.show()