# 🫀 Heart Disease Prediction - Monitoring & Alerting (MLOps)

<p align="center">
  <a href="https://github.com/xebec51">
    <img src="https://img.shields.io/badge/GitHub-xebec51-blue?logo=github" />
  </a>
  <a href="https://www.linkedin.com/in/rinaldiruslan">
    <img src="https://img.shields.io/badge/LinkedIn-rinaldiruslan-0A66C2?logo=linkedin&logoColor=white" />
  </a>
  <a href="https://www.instagram.com/rinaldiruslan/">
    <img src="https://img.shields.io/badge/Instagram-rinaldiruslan-E4405F?logo=instagram" />
  </a>
  <a href="https://www.tiktok.com/@rinaldiruslan">
    <img src="https://img.shields.io/badge/TikTok-rinaldiruslan-000000?logo=tiktok&logoColor=white" />
  </a>
  <br/>
  <a href="https://opensource.org/licenses/MIT">
    <img src="https://img.shields.io/badge/License-MIT-blue.svg" />
  </a>
  <img src="https://img.shields.io/badge/MLOps-Observability-orange" />
</p>

---

🌐 **Submission dari Kelas**:
[Membangun Sistem Machine Learning - Dicoding](https://www.dicoding.com/academies/713)

🏆 **Status Kelulusan**: Lulus dengan Predikat Memuaskan (Bintang 5 / Advanced)

### 🎓 Sertifikat Kelulusan Resmi
Sebagai bukti pemenuhan kriteria kompetensi tingkat lanjut (*Advanced*), berikut adalah sertifikat kelulusan dari Dicoding. *Klik pada gambar di bawah:*

<div style="display: flex; flex-direction: row; gap: 8px; justify-content: center; align-items: center;">
  <a href="https://www.dicoding.com/certificates/RVZK0M64MZD5" style="flex: 0 0 auto;">
    <img src="assets/sertifikat_page_1.jpg" style="width: 48%; max-width:360px; height: auto; display: block;" alt="Sertifikat Halaman 1" />
  </a>
  <a href="https://www.dicoding.com/certificates/RVZK0M64MZD5" style="flex: 0 0 auto;">
    <img src="assets/sertifikat_page_2.jpg" style="width: 48%; max-width:360px; height: auto; display: block;" alt="Sertifikat Halaman 2" />
  </a>
</div>

---

## 🔗 Ekosistem Proyek (End-to-End MLOps)

Proyek ini merupakan bagian dari arsitektur MLOps berskala produksi yang dipecah menjadi 4 repositori terpisah untuk merepresentasikan siklus kerja *microservices* dan integrasi sistem yang utuh:

1. 📊 **[Eksperimen & Preprocessing Data](https://github.com/xebec51/eksperimen_sml_rinaldi)**
2. 🧠 **[Pembangunan Model & MLflow Tracking](https://github.com/xebec51/mlsystem-heart-disease-rinaldi)**
3. ⚙️ **[Workflow CI/CD & Dockerization](https://github.com/xebec51/workflow-ci-rinaldi)**
4. 📈 **[Monitoring & Logging (Prometheus/Grafana)](https://github.com/xebec51/heart-disease-monitoring-rinaldi)** 📍 *(Anda berada di sini)*

---

## 📌 Deskripsi Proyek

Repositori ini adalah tahap pamungkas dari siklus MLOps (*Deployment & Observability*). Di sini, model Machine Learning yang telah dilatih disimulasikan untuk melayani permintaan (*inference*) secara *real-time* (*Model Serving*). 

Untuk memastikan keandalan sistem berskala produksi, skrip di dalam repositori ini bertugas untuk mengekspos metrik performa secara langsung (*live*) menggunakan **Prometheus Exporter**, divisualisasikan melalui *dashboard* interaktif **Grafana**, dan dilengkapi dengan sistem **Alerting** proaktif guna mendeteksi anomali seperti lonjakan memori, *latency*, hingga *error rate*.

---

## 🚀 Key Highlights

* ✅ **Model Serving:** Simulasi penyajian model lokal yang terbukti siap melayani *request inference* secara kontinu (`inference.py` & `auto_request.py`).
* ✅ **Prometheus Exporter:** Mengumpulkan instrumen metrik esensial dari sistem dan model (seperti *Latency*, *CPU Usage*, *Request Count*, dan *Error Count*).
* ✅ **Grafana Observability (Advanced Tier):** Menyajikan visualisasi *real-time* secara holistik dengan menampilkan total **12 metrik operasional** yang berbeda dalam satu *dashboard*.
* ✅ **Proactive Alerting:** Menerapkan 3 aturan notifikasi otomatis (CPU Alert, Latency Alert, Request Rate Alert) lengkap dengan bukti *firing/trigger* apabila batas ambang (*threshold*) terlampaui.

---

## 📊 Visualisasi Monitoring & Alerting

### Grafana Full Dashboard (12 Metrik Advanced)
![Dashboard Utama](5.bukti%20monitoring%20Grafana/1.monitoring_dashboard_full.png)

### Bukti Firing Alerting (Notifikasi Grafana)
<div style="display: flex; flex-direction: row; gap: 10px; justify-content: center; align-items: center;">
  <img src="6.bukti%20alerting%20Grafana/2.notifikasi_cpu_alert.png" style="width: 32%;" alt="CPU Alert" />
  <img src="6.bukti%20alerting%20Grafana/4.notifikasi_latency_alert.png" style="width: 32%;" alt="Latency Alert" />
  <img src="6.bukti%20alerting%20Grafana/6.notifikasi_request_rate_alert.png" style="width: 32%;" alt="Request Rate Alert" />
</div>

---

## 📂 Struktur Proyek

```bash
.
├── assets/
│   ├── sertifikat_page_1.jpg                # File Gambar Sertifikat Hal 1
│   └── sertifikat_page_2.jpg                # File Gambar Sertifikat Hal 2
├── 1.bukti_serving.jpg                      # Tangkapan layar bukti serving lokal
├── 2.prometheus.yml                         # Konfigurasi target scraping Prometheus
├── 3.prometheus_exporter.py                 # Exporter metrik custom Python
├── 4.bukti monitoring Prometheus/           # Bukti 5 metrik native Prometheus
├── 5.bukti monitoring Grafana/              # Bukti 12 panel dashboard Grafana (Advanced)
├── 6.bukti alerting Grafana/                # Bukti rules & notifikasi Alerting Grafana
├── auto_request.py                          # Script simulator beban lalu lintas request
├── inference.py                             # Script utama serving model & metrik
└── README.md

```

---

## 🛠️ Teknologi yang Digunakan

* Python (`prometheus-client`, `requests`)
* Prometheus (Metrics Scraping & Time-Series DB)
* Grafana (Data Visualization & Alert Manager)

---

## 👤 Author

**Muh. Rinaldi Ruslan**

* 💻 GitHub: https://github.com/xebec51
* 💼 LinkedIn: https://www.linkedin.com/in/rinaldiruslan
* 📸 Instagram: https://www.instagram.com/rinaldiruslan/
* 🎵 TikTok: https://www.tiktok.com/@rinaldiruslan

---

## 📄 Lisensi

Proyek ini dilisensikan di bawah **MIT License**.