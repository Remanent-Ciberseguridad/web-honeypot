# 🛡️ Web Honeypot — Remanent Solutions

A web honeypot simulating a corporate admin login portal, built to capture and analyze unauthorized access attempts.

> Personal cybersecurity project by [@Remanent] — built as part of my learning path into offensive/defensive security.

---

## 📌 What is this?

A **honeypot** is a decoy system designed to attract attackers and log their behavior without them knowing.

This project simulates a fake admin portal for a fictional company (**Remanent Solutions**) and captures:

- IP address of the attacker
- Username and password attempted
- Browser / tool used (User-Agent)
- Timestamp of each attempt

---

## 🧱 Stack

| Component | Technology |
|---|---|
| Web server | Nginx |
| Backend / capture | Python 3 + Flask |
| Log storage | JSON |
| Attack simulation | Hydra |
| Data analysis | Python + Matplotlib |

---

## 📁 Project Structure

honeypot/
├── web/
│   └── wp-login.html       # Fake login page
├── logs/
│   └── intentos.json       # Captured login attempts
├── scripts/
│   ├── honeypot.py         # Flask server — captures attempts
│   ├── analisis.py         # Analysis + chart generation
│   ├── usuarios.txt        # Usernames wordlist
│   └── passwords.txt       # Passwords wordlist
└── informe/
└── grafica.png         # Generated attack analysis chart

---

## ⚙️ Setup

### Requirements
- Kali Linux (or any Debian-based distro)
- Python 3
- Nginx

### Install dependencies
```bash
sudo apt install nginx python3 python3-pip -y
pip3 install flask matplotlib --break-system-packages
```

### Deploy the fake login page
```bash
sudo cp web/wp-login.html /var/www/html/wp-login.html
sudo systemctl start nginx
```

### Run the honeypot
```bash
python3 scripts/honeypot.py
```

The honeypot listens on port `5000`. Access it at:

---

http://localhost:5000/wp-login.html

---

## 🔫 Simulating an attack (Hydra)

```bash
hydra -L scripts/usuarios.txt \
      -P scripts/passwords.txt \
      -s 5000 \
      <TARGET_IP> \
      http-post-form \
      "/wp-login.html:log=^USER^&pwd=^PASS^:Access Denied"
```

---

## 📊 Analysis

Run the analysis script to generate statistics and charts:

```bash
python3 scripts/analisis.py
```

### Sample output

========================================
REMANENT SOLUTIONS — HONEYPOT REPORT
Total attempts captured: 24
Unique IPs:              1
Unique usernames tried:  3
Unique passwords tried:  19

---

## 📈 Results

![Attack Analysis Chart](informe/grafica.png)

---

## ⚠️ Disclaimer

This project was built **exclusively for educational purposes** in a controlled local environment.
No real systems were targeted. All attacks were simulated against a local VM.

---

## 👤 Author

**Remanent** — Cybersecurity enthusiast & junior looking for first opportunity.

- 🐙 GitHub: [@Remanent-Ciberseguridad](https://github.com/Remanent-Ciberseguridad)
- 🔗 LinkedIn: [Josias Lopez Mora](https://www.linkedin.com/in/josiaslopezmora/)
