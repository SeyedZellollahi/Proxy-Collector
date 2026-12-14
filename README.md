<div align="center">

<img src="assets/banner.svg" alt="Proxy-Collector Banner" width="100%" />

<br/>

<img src="assets/logo.svg" alt="Proxy-Collector Logo" width="110" />

# 🛰️ Proxy-Collector

**جمع‌آوری، اعتبارسنجی و انتشار خودکار پروکسی‌های MTProto تلگرام**

**Automated collection, validation & publishing of Telegram MTProto proxies**

<br/>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-Automated-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Made by SeyedZellollahi](https://img.shields.io/badge/Made_by-SeyedZellollahi-8B5CF6?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

<br/>

[![Dashboard](https://img.shields.io/badge/🌐_Live_Dashboard-Open-6366F1?style=for-the-badge)](https://seyedzellollahi.github.io/Proxy-Collector/)
[![Proxies.txt](https://img.shields.io/badge/📥_proxies.txt-Raw-10B981?style=for-the-badge)](https://raw.githubusercontent.com/SeyedZellollahi/Proxy-Collector/main/proxies.txt)
[![Proxies.json](https://img.shields.io/badge/🧾_proxies.json-Raw-F59E0B?style=for-the-badge)](https://raw.githubusercontent.com/SeyedZellollahi/Proxy-Collector/main/proxies.json)

</div>

---

## 📖 فهرست / Table of Contents

- [🇮🇷 فارسی](#-فارسی)
  - [درباره پروژه](#درباره-پروژه)
  - [ویژگی‌ها](#ویژگی‌ها)
  - [داشبورد وب](#داشبورد-وب)
  - [نحوه کار](#نحوه-کار)
  - [راه‌اندازی](#راه‌اندازی)
  - [پیکربندی](#پیکربندی)
  - [ساختار پروژه](#ساختار-پروژه)
  - [اعتبارسنجی عمیق (اختیاری)](#اعتبارسنجی-عمیق-اختیاری)
  - [نکات نگهداری](#نکات-نگهداری)
  - [توسعه‌دهنده](#توسعه‌دهنده)
- [🇬🇧 English](#-english)
  - [About](#about)
  - [Features](#features)
  - [Web Dashboard](#web-dashboard)
  - [How It Works](#how-it-works)
  - [Setup](#setup)
  - [Configuration](#configuration)
  - [Project Structure](#project-structure)
  - [Deep Validation (Optional)](#deep-validation-optional)
  - [Maintenance Notes](#maintenance-notes)
  - [Author](#author)
- [📄 License](#-license)

---

## 🇮🇷 فارسی

### درباره پروژه

**Proxy-Collector** یک ابزار متن‌باز و بدون سرور است که به صورت خودکار پروکسی‌های **MTProto** تلگرام را از منابع عمومی (کانال‌های تلگرام، مخازن گیت‌هاب و API سایت‌ها) جمع‌آوری می‌کند، آن‌ها را از نظر دسترس‌پذیری و صحت ساختار `secret` اعتبارسنجی می‌کند و خروجی نهایی را در قالب‌های ساده و ساختاریافته منتشر می‌کند. این پروژه به‌طور خاص برای کاربران ایرانی و همه کسانی که در محیط‌های محدود به دنبال پروکسی‌های به‌روز و کارآمد هستند طراحی شده است.

> 🔗 توسعه‌دهنده: **[SeyedZellollahi](https://github.com/SeyedZellollahi)**

### ویژگی‌ها

- ✅ **جمع‌آوری چندمنبعی**: کانال‌های عمومی تلگرام (از طریق `t.me/s/`)، فایل‌های خام GitHub و API سایت‌ها.
- ✅ **اعتبارسنجی سریع و همزمان**: تست TCP با کنترل همزمانی و تایم‌اوت قابل تنظیم.
- ✅ **اعتبارسنجی عمیق اختیاری**: انجام handshake واقعی MTProto با Telethon (در صورت تنظیم `TELEGRAM_API_ID` و `TELEGRAM_API_HASH`).
- ✅ **کش هوشمند**: جلوگیری از تست مکرر پروکسی‌های سالم در اجراهای پیاپی.
- ✅ **تشخیص Fake-TLS**: شناسایی پروکسی‌هایی که `secret` آن‌ها با `ee` شروع می‌شود و برای دور زدن فیلترینگ مناسب‌ترند.
- ✅ **داشبورد وب تک‌فایلی**: رابط کاربری مدرن با فیلتر، جستجو، مرتب‌سازی، صفحه‌بندی هوشمند و حالت تاریک/روشن.
- ✅ **خروجی‌های آماده**: `proxies.txt` (لینک‌های `tg://`) و `proxies.json` (ساختاریافته با آمار).
- ✅ **Heartbeat خودکار**: جلوگیری از غیرفعال شدن Workflow پس از ۶۰ روز عدم فعالیت.
- ✅ **بدون سرور**: اجرا روی GitHub Actions به‌صورت رایگان.

### داشبورد وب

یک داشبورد **تک‌فایلی** (`index.html`) با طراحی شیک و امکانات پیشرفته:

- 🔍 جستجوی زنده بر اساس هاست، پورت، منبع یا secret
- 🎛️ فیلتر بر اساس Fake-TLS / Plain
- 🔃 مرتب‌سازی بر اساس پینگ (صعودی/نزولی) یا هاست
- 📄 صفحه‌بندی هوشمند (پیش‌فرض ۵۰ مورد در صفحه، با نمایش پارت‌ها)
- 🌙 حالت تاریک/روشن با ذخیره‌سازی در `localStorage`
- 📋 کپی سریع لینک پروکسی با یک کلیک
- 📊 آمار زنده (تعداد کل، Fake-TLS، زنده‌ها، آخرین به‌روزرسانی)

برای مشاهده، کافی است `index.html` را در مرورگر باز کنی یا آن را در GitHub Pages فعال کنی.

### نحوه کار

1. **جمع‌آوری**: منابع تعریف‌شده در `config.yaml` به‌صورت موازی خوانده می‌شوند.
2. **حذف تکراری‌ها**: پروکسی‌های یکتا بر اساس `host:port:secret` نگه داشته می‌شوند.
3. **کش**: پروکسی‌هایی که اخیراً تأیید شده‌اند، بدون تست مجدد وارد لیست نهایی می‌شوند.
4. **اعتبارسنجی**: پروکسی‌های جدید یا کهنه با تست TCP (و در صورت فعال بودن، handshake واقعی) بررسی می‌شوند.
5. **انتشار**: نتایج در `proxies.txt`، `proxies.json` و `heartbeat.txt` ذخیره و به مخزن push می‌شوند.

### راه‌اندازی

#### ۱. ساخت مخزن

یک مخزن عمومی با نام `Proxy-Collector` بساز و همه‌ی فایل‌های این پروژه را در آن قرار بده.

#### ۲. فعال‌سازی GitHub Actions

- به تب **Actions** برو.
- اگر Workflow غیرفعال است، روی **Enable** بزن.
- اولین اجرا را دستی از **Proxy Collector → Run workflow** انجام بده.

#### ۳. فعال‌سازی GitHub Pages (برای داشبورد)

- به **Settings → Pages** برو.
- Source را روی **Deploy from a branch** و شاخه‌ی `main` و پوشه‌ی `/ (root)` قرار بده.
- پس از چند دقیقه، داشبورد از طریق `https://<USER>.github.io/Proxy-Collector/` در دسترس خواهد بود.

#### ۴. اجرای محلی (اختیاری)

```bash
python -m venv .venv
source .venv/bin/activate      # ویندوز: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

### پیکربندی

فایل `config.yaml` را ویرایش کن:

```yaml
settings:
  max_concurrent_checks: 60
  tcp_timeout: 4
  max_age_hours: 24
  enable_deep_validation: false

telegram_channels:
  - MTProxyTg
  - MTProtoProxies

github_sources:
  - https://raw.githubusercontent.com/...

web_sources:
  - https://mtpro.xyz/api/?type=mtproto
```

### ساختار پروژه

```text
Proxy-Collector/
├── .github/workflows/collector.yml   # GitHub Actions
├── src/
│   ├── main.py                       # نقطه ورود
│   ├── config.py                     # بارگذاری تنظیمات و کش
│   ├── models.py                     # مدل‌های داده
│   ├── sources.py                    # جمع‌آوری از منابع
│   ├── validator.py                  # اعتبارسنجی
│   └── exporter.py                   # خروجی‌ها
├── assets/
│   ├── logo.svg                      # لوگوی اختصاصی
│   └── banner.svg                    # بنر متحرک README
├── index.html                        # داشبورد تک‌فایلی
├── config.yaml
├── requirements.txt
├── heartbeat.txt
└── README.md
```

### اعتبارسنجی عمیق (اختیاری)

برای انجام handshake واقعی MTProto، مراحل زیر را طی کن:

1. از [my.telegram.org](https://my.telegram.org) یک `api_id` و `api_hash` بگیر.
2. در مخزن، به **Settings → Secrets and variables → Actions** برو و دو Secret با نام‌های `TELEGRAM_API_ID` و `TELEGRAM_API_HASH` اضافه کن.
3. در `config.yaml` مقدار `enable_deep_validation` را روی `true` قرار بده.
4. `telethon` را به `requirements.txt` اضافه کن.

> ⚠️ توجه: اعتبارسنجی عمیق کندتر است و به منابع بیشتری نیاز دارد. برای شروع، همان تست TCP کافی است.

### نکات نگهداری

- **مشکل ۶۰ روز**: GitHub به‌طور خودکار Workflowهای زمان‌بندی‌شده در مخازن عمومی را پس از ۶۰ روز عدم فعالیت غیرفعال می‌کند. چون هر اجرا `heartbeat.txt` را به‌روزرسانی و کامیت می‌کند، مخزن همیشه فعال می‌ماند.
- **منابع**: اگر یک منبع خراب شد، از `config.yaml` حذفش کن یا منبع جایگزین اضافه کن. منابع را دوره‌ای بررسی کن.
- **کش**: فایل `.cache/proxies.json` در Actions کش می‌شود و به‌صورت خودکار مدیریت می‌گردد.

### توسعه‌دهنده

<div align="center">

**SeyedZellollahi**

[![GitHub](https://img.shields.io/badge/GitHub-SeyedZellollahi-181717?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

</div>

---

## 🇬🇧 English

### About

**Proxy-Collector** is a serverless, open-source tool that automatically collects **Telegram MTProto** proxies from public sources (Telegram channels, GitHub repositories, and web APIs), validates their reachability and secret format, and publishes the results in both human-readable and machine-readable formats. It is designed with a focus on users in restricted regions (especially Iran) who need fresh, working proxies.

> 🔗 Author: **[SeyedZellollahi](https://github.com/SeyedZellollahi)**

### Features

- ✅ **Multi-source collection**: Public Telegram channels (via `t.me/s/`), raw GitHub files, and web APIs.
- ✅ **Fast concurrent validation**: TCP checks with configurable concurrency and timeout.
- ✅ **Optional deep validation**: Real MTProto handshake via Telethon (if `TELEGRAM_API_ID` and `TELEGRAM_API_HASH` are set).
- ✅ **Smart cache**: Avoids re-testing healthy proxies across runs.
- ✅ **Fake-TLS detection**: Flags proxies whose `secret` starts with `ee` — these are more resilient against censorship.
- ✅ **Single-file web dashboard**: Modern UI with filtering, search, sorting, smart pagination, and dark/light mode.
- ✅ **Ready-to-use outputs**: `proxies.txt` (one `tg://` link per line) and `proxies.json` (structured with stats).
- ✅ **Heartbeat mechanism**: Prevents GitHub from disabling scheduled workflows after 60 days of inactivity.
- ✅ **Zero infrastructure**: Runs for free on GitHub Actions.

### Web Dashboard

A **single-file** dashboard (`index.html`) with a polished UI and advanced features:

- 🔍 Live search by host, port, source, or secret
- 🎛️ Filter by Fake-TLS / Plain
- 🔃 Sort by ping (asc/desc) or host
- 📄 Smart pagination (default 50 items per page, with part navigation)
- 🌙 Dark/light mode with `localStorage` persistence
- 📋 One-click copy of proxy links
- 📊 Live stats (total, Fake-TLS, alive, last updated)

Open `index.html` in a browser, or enable GitHub Pages to host it.

### How It Works

1. **Collect** from all configured sources in parallel.
2. **Deduplicate** by `host:port:secret`.
3. **Cache**: Recently validated proxies skip re-testing.
4. **Validate**: New or stale proxies are checked via TCP (and optionally a real handshake).
5. **Publish**: Results are written to `proxies.txt`, `proxies.json`, and `heartbeat.txt`, then committed back to the repo.

### Setup

#### 1. Create the repository

Create a public repo named `Proxy-Collector` and add all project files.

#### 2. Enable GitHub Actions

- Go to the **Actions** tab.
- Click **Enable** if prompted.
- Run the workflow manually once: **Proxy Collector → Run workflow**.

#### 3. Enable GitHub Pages (for the dashboard)

- Go to **Settings → Pages**.
- Source: **Deploy from a branch** → `main` → `/ (root)`.
- Your dashboard will be available at `https://<USER>.github.io/Proxy-Collector/`.

#### 4. Local run (optional)

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.main
```

### Configuration

Edit `config.yaml`:

```yaml
settings:
  max_concurrent_checks: 60
  tcp_timeout: 4
  max_age_hours: 24
  enable_deep_validation: false

telegram_channels:
  - MTProxyTg
  - MTProtoProxies

github_sources:
  - https://raw.githubusercontent.com/...

web_sources:
  - https://mtpro.xyz/api/?type=mtproto
```

### Project Structure

```text
Proxy-Collector/
├── .github/workflows/collector.yml
├── src/
│   ├── main.py
│   ├── config.py
│   ├── models.py
│   ├── sources.py
│   ├── validator.py
│   └── exporter.py
├── assets/
│   ├── logo.svg
│   └── banner.svg
├── index.html
├── config.yaml
├── requirements.txt
├── heartbeat.txt
└── README.md
```

### Deep Validation (Optional)

To perform a real MTProto handshake:

1. Get `api_id` and `api_hash` from [my.telegram.org](https://my.telegram.org).
2. Add them as repository secrets: `TELEGRAM_API_ID` and `TELEGRAM_API_HASH`.
3. Set `enable_deep_validation: true` in `config.yaml`.
4. Add `telethon` to `requirements.txt`.

> ⚠️ Deep validation is slower and consumes more resources. TCP-only validation is sufficient for most use cases.

### Maintenance Notes

- **60-day rule**: GitHub automatically disables scheduled workflows in public repos after 60 days of inactivity. Because every run updates and commits `heartbeat.txt`, the repository stays active.
- **Sources**: If a source breaks, remove it from `config.yaml` or replace it. Periodically audit your sources.
- **Cache**: `.cache/proxies.json` is managed automatically by the workflow.

### Author

<div align="center">

**SeyedZellollahi**

[![GitHub](https://img.shields.io/badge/GitHub-SeyedZellollahi-181717?style=for-the-badge&logo=github)](https://github.com/SeyedZellollahi)

</div>

---

## 📄 License

MIT © [SeyedZellollahi](https://github.com/SeyedZellollahi)
