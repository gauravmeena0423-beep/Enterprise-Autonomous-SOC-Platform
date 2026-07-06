# 🐙 GITHUB SAFE UPLOAD GUIDE (Bina API Keys Ke)

Ye guide aapko batayegi ki humne abhi tak jo **28-Layer SOC Fortress, 5,200+ Rules, Playbooks, Purple Team Scripts aur VM 1 Configs** banaye hain, unko **GitHub par safe tarike se upload kaise karna hai** bina kisi asli API key ko leak kiye!

---

## 🛡️ Step 1: Humne Security Ka Kya Arrangement Kiya Hai?
1. **`.gitignore` file banayi gayi hai:** Iske andar `backend/.env`, `*.env`, aur sabhi secret files ko lock kar diya gaya hai. Git ab in files ko kabhi dekhega hi nahi aur GitHub par kabhi nahi bhejega!
2. **`backend/.env.example` banaya gaya hai:** Ye ek dummy template hai jo GitHub par jayega taaki agar kal ko aap kisi aur PC par download karo toh wahan aapko pata rahe ki kahan keys daalni hain.

---

## 🚀 Step 2: GitHub Par Naya Repository Banao
1. Browser me **`https://github.com/new`** open karo.
2. **Repository name:** `Enterprise-Autonomous-SOC-Platform` (ya jo bhi naam aapko pasand ho).
3. **Visibility:** `Private` ya `Public` select karo.
4. **"Add a README file" aur ".gitignore" ko UNCHECKED rakhna** *(kyunki humne ye pehle se folder me bana diye hain)*.
5. **"Create repository"** button par click karo!

---

## 💻 Step 3: Apne Folder Se GitHub Par Push Karo (5 Simple Commands)
Apne Windows Laptop par **CMD** ya **PowerShell** open karo aur is folder me aao:
```powershell
cd C:\Users\gaura\OneDrive\Desktop\soc
```

Ab wahan ek-ek karke ye 5 commands run kar do:

### 1. Git Initialize Karo
```powershell
git init
```

### 2. Check Karo Ki Koi Secret File Toh Add Nahi Ho Rahi (Safety Check)
```powershell
git status
```
*(Dhayan se dekhna: wahan list me `backend/.env` bilkul NAHI dikhna chahiye! Kyunki `.gitignore` ne use rok diya hai).*

### 3. Sabhi Files Ko Staging Me Add Karo
```powershell
git add .
```

### 4. Commit Message Likh Kar Save Karo
```powershell
git commit -m "🚀 Initial Release: 28-Layer Autonomous SOC Fortress with 5,200+ Rules & VM1 Edge"
```

### 5. GitHub Repository Se Connect Karke Upload (Push) Kar Do!
*(Wahan GitHub page par jo link mila tha use yahan daalo, e.g., `https://github.com/YourUsername/RepositoryName.git`)*
```powershell
git branch -M main
git remote add origin https://github.com/YourUsername/YourRepositoryName.git
git push -u origin main
```

---

## 🎉 DONE!
Aapke saare 28 UI dashboards, Python APIs, 5,200 YARA/Sigma rules aur VM configurations GitHub par secure tarike se backup ho jayenge, aur **aapki ek bhi API key leak nahi hogi!**
Ab jab aapka mann kare, hum aage ke **VM 2 (Wazuh SIEM Brain)** aur **VM 3 (Honeypot)** ko build karenge! 👑🔥🛡️
