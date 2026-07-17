# 🚀 ПОЛНОЕ РУКОВОДСТВО ПО DEPLOY AI INSTAGRAM VIDEO SYSTEM

## 📋 СОДЕРЖАНИЕ
1. [Обзор системы](#-обзор-системы)
2. [Локальный запуск](#-локальный-запуск)
3. [Deploy на Railway](#-deploy-на-railway)
4. [Настройка после deploy](#-настройка-после-deploy)
5. [Использование системы](#-использование-системы)
6. [Troubleshooting](#-troubleshooting)

---

## 🎯 Обзор системы

**AI Instagram Video System** — веб-приложение для создания вирусного контента для Instagram:

- 🪝 **Генератор Hooks** — создание цепляющих заголовков
- 📊 **Аналитика видео** — анализ метаданных и контента
- 🔮 **Предсказание вирусности** — оценка viral potential
- 🎥 **Инструменты видео** — обрезка, thumbnail
- 📅 **Планировщик** — оптимальное время для постов

---

## 💻 ЛОКАЛЬНЫЙ ЗАПУСК

### Шаг 1: Установка Python
Убедись что установлен Python 3.9+:
```bash
python --version
# или
python3 --version
```

Если Python не установлен — скачай с https://python.org

### Шаг 2: Установка зависимостей
```bash
cd C:\Users\User\.openclaw\workspace\instagram_video_system

pip install -r requirements.txt
```

Или вручную:
```bash
pip install flask moviepy opencv-python Pillow pydub numpy requests
```

### Шаг 3: Запуск
```bash
python app.py
```

Или:
```bash
flask run --port=5000
```

### Шаг 4: Открытие
Открой в браузере:
```
http://localhost:5000
```

---

## ☁️ DEPLOY НА RAILWAY

### Вариант 1: Через GitHub (рекомендуется)

#### Шаг 1: Создай GitHub репозиторий
1. Зайди на https://github.com
2. Нажми "New repository"
3. Назови `instagram-video-system`
4. Нажми "Create repository"

#### Шаг 2: Загрузи код на GitHub
```bash
cd C:\Users\User\.openclaw\workspace\instagram_video_system

# Инициализируй git (если не инициализирован)
git init

# Добавь все файлы
git add .

# Коммит
git commit -m "Initial commit - AI Instagram Video System"

# Добавь remote (замени URL на свой)
git remote add origin https://github.com/YOUR_USERNAME/instagram-video-system.git

# Push
git branch -M main
git push -u origin main
```

#### Шаг 3: Подключи к Railway
1. Зайди на https://railway.app
2. Нажми "Login" → "Login with GitHub"
3. Нажми "New Project"
4. Выбери "Deploy from GitHub repo"
5. Выбери репозиторий `instagram-video-system`
6. Railway автоматически найдёт Dockerfile

#### Шаг 4: Настройка
 Railway сам настроит всё по Dockerfile!

После deploy:
- Railway покажет URL типа: `https://instagram-video-system.up.railway.app`
- Это твой working URL!

---

### Вариант 2: Через Railway CLI

#### Шаг 1: Установи Railway CLI
```bash
npm install -g @railway/cli
```

Или через npx:
```bash
npx @railway/cli
```

#### Шаг 2: Login
```bash
railway login
```

#### Шаг 3: Deploy
```bash
cd C:\Users\User\.openclaw\workspace\instagram_video_system

railway init
railway up
```

#### Шаг 4: Получи URL
```bash
railway status
# или
railway open
```

---

### Вариант 3: Через Railway UI (без CLI)

#### Шаг 1: Запакуй проект
```bash
cd C:\Users\User\.openclaw\workspace
Compress-Archive -Path "instagram_video_system" -DestinationPath "instagram_video_system.zip"
```

#### Шаг 2: Deploy
1. Зайди на https://railway.app
2. Нажми "New Project" → "Empty Service"
3. Нажми "Deploy" → "Upload Files"
4. Загрузи архив

---

## ⚙️ НАСТРОЙКА ПОСЛЕ DEPLOY

### Переменные окружения (Railway Dashboard)

В Railway Dashboard → Variables:

| Variable | Value | Description |
|----------|-------|-------------|
| `PORT` | `5000` | Порт приложения |
| `FLASK_DEBUG` | `false` | Режим отладки |
| `MAX_CONTENT_LENGTH` | `524288000` | Макс размер файла (500MB) |

### Домен (Custom Domain)

1. Railway Dashboard → Settings → Domains
2. Add Domain
3. Введи свой домен (например `video.yoursite.com`)
4. Добавь DNS записи:
   - CNAME: `cname.up.railway.app`

### Мониторинг

В Railway Dashboard доступны:
- **Logs** — логи приложения
- **Metrics** — использование CPU/RAM
- **Deployments** — история deploy

---

## 📖 ИСПОЛЬЗОВАНИЕ СИСТЕМЫ

### Главная страница
Открой URL приложения — увидишь дашборд с 5 вкладками:

---

### 🪝 Вкладка Hooks
**Генерация вирусных заголовков**

1. Выбери количество hooks (1-20)
2. Выбери категорию (или "All")
3. Нажми "Generate Hooks"
4. Копируй понравившиеся hooks

**Категории:**
- 😱 **Shock** — шокирующие факты
- 🤔 **Question** — интригующие вопросы
- 💡 **Statement** — сильные утверждения
- 🎯 **Challenge** — челленджи
- 🔥 **Trend** — трендовые темы

---

### 📊 Вкладка Analytics
**Анализ видео**

1. Загрузи видео (drag & drop или клик)
2. Система проанализирует:
   - Длительность, разрешение, FPS
   - Количество смен сцен
   - Уровень движения
   - Яркость
   - Наличие лиц

---

### 🔮 Вкладка Viral Predictor
**Предсказание вирусности**

1. Введи hook/title
2. Введи описание
3. Введи хэштеги (через запятую)
4. Укажи длительность видео
5. Укажи текущие просмотры
6. Нажми "Predict Viral Potential"

**Оценка:**
- 80-100: 🔥 ВИРУСНЫЙ
- 50-79: ✅ ХОРОШИЙ
- 30-49: ⚠️ СРЕДНИЙ
- 0-29: ❌ СЛАБЫЙ

---

### 🎥 Вкладка Video Tools
**Инструменты для работы с видео**

#### Trim Video (Обрезка):
1. Выбери видео
2. Укажи начальную точку (секунды)
3. Укажи длительность (секунды)
4. Нажми "Trim Video"
5. Скачай результат

#### Create Thumbnail:
1. Выбери видео
2. Укажи timestamp (секунда для захвата кадра)
3. Нажми "Create Thumbnail"
4. Скачай превью

---

### 📅 Вкладка Schedule
**Планирование контента**

1. Выбери тему контента:
   - General — универсальный
   - Business — для бизнеса
   - Entertainment — развлекательный

2. Нажми "Generate Weekly Plan"
3. Получи план на неделю с оптимальным временем

---

## 🔧 TROUBLESHOOTING

### Ошибка "Module not found"

```bash
pip install -r requirements.txt
```

### Ошибка "Port already in use"

Измени порт:
```bash
PORT=5001 python app.py
```

### Railway: Build failed

Проверь Dockerfile:
```dockerfile
# Убедись что используешь правильную версию Python
FROM python:3.11-slim

# Убедись что ffmpeg установлен
RUN apt-get update && apt-get install -y ffmpeg
```

### Railway: Application error

Проверь логи:
```bash
railway logs
```

Частые проблемы:
- Неправильный путь к файлам
- Отсутствуют переменные окружения
- Ошибка в коде

### Railway: 502 Bad Gateway

Приложение не запустилось. Проверь:
```bash
railway status
railway logs
```

### Проблема с загрузкой файлов

В Railway есть лимит на размер. Для больших файлов используй:
- S3 / Cloud Storage
- CDN

---

## 📁 СТРУКТУРА ПРОЕКТА

```
instagram_video_system/
├── app.py                 # Flask приложение (WEB)
├── main.py               # CLI интерфейс
├── video_processor.py    # Ядро обработки видео
├── requirements.txt      # Python зависимости
├── Dockerfile            # Для Docker/Railway
├── railway.json          # Конфиг Railway
├── .dockerignore         # Исключения для Docker
├── README.md             # Документация
├── DEPLOY_GUIDE.md       # Это руководство
├── templates/
│   └── dashboard.html    # UI дашборда
├── uploads/              # Загруженные видео
└── outputs/             # Результаты
```

---

## 🌐 АРХИТЕКТУРА

```
┌─────────────────────────────────────────────────────────────┐
│                        USER                                │
│                     (Browser)                              │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    RAILWAY CLOUD                            │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Flask Application                       │   │
│  │  ┌─────────┐  ┌──────────┐  ┌─────────────────┐   │   │
│  │  │  Hooks   │  │ Analytics │  │   Video Tools  │   │   │
│  │  │ Generator│  │   API     │  │   (FFmpeg)     │   │   │
│  │  └─────────┘  └──────────┘  └─────────────────┘   │   │
│  └─────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 💡 СОВЕТЫ ПО ОПТИМИЗАЦИИ

### Для Production:
1. Используй Gunicorn вместо Flask dev server:
```dockerfile
RUN pip install gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "app:app"]
```

2. Добавь Redis для кэширования
3. Используй S3 для хранения файлов
4. Добавь CDN (CloudFlare и т.д.)

### Безопасность:
1. Не храни файлы в git
2. Используй .dockerignore
3. НеCommit пароли/ключи
4. Используй environment variables

---

## 📞 ПОДДЕРЖКА

- Telegram: @YuVitaLIY
- GitHub Issues: создай issue в репозитории

---

*Создано Optimus AI 🤖*
