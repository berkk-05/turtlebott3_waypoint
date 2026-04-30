# TurtleBot3: SLAM ile Haritalama ve Otonom Waypoint Navigasyonu 🐢🗺️

Bu proje, ROS1 Noetic ve Gazebo kullanılarak simüle edilen bir TurtleBot3 robotunun sıfırdan bir ortamın haritasını çıkarmasını, bu haritayı kaydetmesini ve ardından önceden belirlenmiş 5 farklı hedef noktasına (waypoint) sırasıyla ve otonom olarak gitmesini sağlayan eksiksiz bir ROS paketidir.

## 🛠️ Gereksinimler

Bu projeyi çalıştırmadan önce sisteminizde Ubuntu 20.04 ve ROS1 Noetic kurulu olmalıdır. Eksik paketleri kurmak için:
```bash
sudo apt-get update
sudo apt-get install ros-noetic-turtlebot3-msgs ros-noetic-turtlebot3 ros-noetic-turtlebot3-simulations
sudo apt-get install ros-noetic-dwa-local-planner
sudo apt-get install ros-noetic-slam-gmapping ros-noetic-map-server
```

## 🚀 Kurulum

1. ROS çalışma alanınızın `src` dizinine gidin ve repoyu klonlayın:
```bash
cd ~/catkin_ws/src
git clone [https://github.com/](https://github.com/)[Senin_Kullanici_Adin]/turtlebott3_waypoint.git
```

2. İndirilen repo içindeki paketin doğru yerleştiğinden emin olun (paket adı `my_pkg` olmalıdır). Çalışma alanınızı derleyin ve Python betiğine çalıştırma izni verin:
```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
chmod +x ~/catkin_ws/src/turtlebott3_waypoint/my_pkg/scripts/bes_noktaya_git.py
```
*(Not: Eğer Python betiğiniz my_pkg dizini içindeyse komut bu şekildedir. Farklı bir klasördeyse yolu ona göre düzenleyin.)*

---

## 🎮 Kullanım Adımları

Projeyi çalıştırmak iki ana aşamadan oluşur: **Haritalama (SLAM)** ve **Navigasyon**.

### AŞAMA 1: Ortamın Haritasını Çıkarmak (SLAM)

**1. Simülasyonu Başlatın:**
Yeni bir terminalde Gazebo ortamını ve robotu başlatın.
```bash
roslaunch turtlebot3_gazebo turtlebot3_world.launch
```

**2. SLAM (Haritalama) Düğümünü Başlatın:**
Yeni bir terminalde haritalama algoritmasını başlatın (RViz açılacaktır).
```bash
roslaunch turtlebot3_slam turtlebot3_slam.launch slam_methods:=gmapping
```

**3. Robotu Sürerek Haritayı Çıkarın:**
Yeni bir terminalde klavye kontrol düğümünü açın. `W, A, S, D, X` tuşları ile robotu gezdirerek RViz üzerinde haritanın tamamen siyah/beyaz (net) olarak oluşmasını sağlayın.
```bash
roslaunch turtlebot3_teleop turtlebot3_teleop_key.launch
```

**4. Haritayı Kaydedin:**
Harita istediğiniz detaya ulaştığında, kaydetmek için yeni bir terminalde şu komutu çalıştırın (Haritanız ana dizine `haritam.yaml` ve `haritam.pgm` olarak kaydedilecektir):
```bash
rosrun map_server map_saver -f ~/haritam
```
*(Haritayı kaydettikten sonra SLAM ve Teleop terminallerini Ctrl+C ile kapatabilirsiniz. Gazebo açık kalsın.)*

---

### AŞAMA 2: Otonom Navigasyon ve Waypoint Görevi

**1. Navigasyonu Başlatın:**
Oluşturduğunuz haritayı kullanarak navigasyon düğümlerini başlatın:
```bash
roslaunch turtlebot3_navigation turtlebot3_navigation.launch map_file:=$HOME/haritam.yaml
```
*(ÖNEMLİ: RViz açıldığında üst menüden "2D Pose Estimate" aracını kullanarak robotun haritadaki başlangıç konumunu ve yönünü doğru bir şekilde ayarlayın.)*

**2. Waypoint (5 Nokta) Betiğini Çalıştırın:**
Robotun belirlediğimiz 5 noktaya sırasıyla gitmesi için yazdığımız ROS düğümünü (`my_pkg` paketinden) başlatın:

```bash
rosrun my_pkg bes_noktaya_git.py
```

---

## 💡 Sorun Giderme (Troubleshooting)

* **Robot "DWA planner failed to produce path" hatası veriyor:** Hedef koordinatları haritada bir engele veya engelin "Inflation Layer" (kabarık güvenlik çemberi) alanına denk gelmiş olabilir. Güvenli noktalara gitmeyi deneyin.
* **Robot olduğu yerde dönüp duruyor (Mala Bağlıyor):** Hedef toleransı çok dar olabilir. `turtlebot3_navigation/param/dwa_local_planner_params.yaml` dosyasından `xy_goal_tolerance` değerini (örn: 0.15) ve `yaw_goal_tolerance` değerini (örn: 0.25) artırarak hassasiyeti esnetebilirsiniz.
```
