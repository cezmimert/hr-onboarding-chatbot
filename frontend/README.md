# HR Chatbot Frontend

React + Vite + Tailwind CSS ile oluşturulmuş modern frontend uygulaması.

## 🚀 Kurulum

### 1. Node.js Kurulumu

Eğer Node.js kurulu değilse:
- https://nodejs.org/ adresinden LTS versiyonunu indirin ve kurun
- Kurulumdan sonra terminali yeniden açın

### 2. Bağımlılıkları Yükleyin

```bash
cd frontend
npm install
```

### 3. Backend'i Başlatın

Backend'in çalıştığından emin olun:

```bash
# Backend klasöründe
python backend/main.py
```

Backend `http://localhost:8000` adresinde çalışmalı.

### 4. Frontend'i Başlatın

```bash
# Frontend klasöründe
npm run dev
```

Frontend `http://localhost:3000` adresinde açılacak.

## 📁 Proje Yapısı

```
frontend/
├── src/
│   ├── components/
│   │   ├── Login.jsx      # Giriş sayfası
│   │   └── Chat.jsx       # Chat arayüzü
│   ├── services/
│   │   └── api.js         # API client
│   ├── App.jsx            # Ana uygulama
│   ├── main.jsx          # Entry point
│   └── index.css         # Tailwind CSS
├── index.html
├── package.json
├── vite.config.js
└── tailwind.config.js
```

## 🎨 Özellikler

- ✅ Modern ve responsive tasarım
- ✅ Login/Logout işlevselliği
- ✅ Gerçek zamanlı chat arayüzü
- ✅ Confidence score gösterimi
- ✅ Loading states ve error handling
- ✅ LocalStorage ile session yönetimi

## 🔧 Geliştirme

```bash
# Development server
npm run dev

# Production build
npm run build

# Preview production build
npm run preview
```


