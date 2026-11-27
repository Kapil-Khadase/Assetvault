# AssetVault — Master System Architecture & Feature Reference Guide

> **Document Version:** 1.0.0  
> **Target Audience:** Developers, System Architects, Security Auditors, and Business Users  
> **Scope:** Comprehensive, end-to-end explanation of every system component, feature, mathematical formula, security implementation, data model, and API endpoint in AssetVault.

---

## Table of Contents
1. [Executive Overview & System Purpose](#1-executive-overview--system-purpose)
2. [High-Level Architecture & Technology Stack](#2-high-level-architecture--technology-stack)
3. [Live Market Rates & Valuation Engine](#3-live-market-rates--valuation-engine)
   - [3-Tier Live Market Synchronization](#31-3-tier-live-market-synchronization)
   - [Indian Landed Duty, Tax & Domestic Benchmark Formula](#32-indian-landed-duty-tax--domestic-benchmark-formula)
   - [Precious Metal Purity Calibration](#33-precious-metal-purity-calibration)
   - [GIA 4Cs Certified Diamond Valuation Engine](#34-gia-4cs-certified-diamond-valuation-engine)
   - [Market Session Tracking & Historical Trends](#35-market-session-tracking--historical-trends)
4. [Portfolio Valuation & Financial Math](#4-portfolio-valuation--financial-math)
5. [Asset Holdings & Lifecycle Management](#5-asset-holdings--lifecycle-management)
   - [Supported Categories & Hallmark Standards](#51-supported-categories--hallmark-standards)
   - [Asset Lifecycle States](#52-asset-lifecycle-states)
   - [Smart Duplicate Detection](#53-smart-duplicate-detection)
   - [Batch Import & Validation Engine](#54-batch-import--validation-engine)
6. [QR Verification & Public Appraisal Certificates](#6-qr-verification--public-appraisal-certificates)
7. [Security, Cryptography & Zero-Knowledge Architecture](#7-security-cryptography--zero-knowledge-architecture)
   - [Client-Side AES-256-GCM Zero-Knowledge Encryption](#71-client-side-aes-256-gcm-zero-knowledge-encryption)
   - [PBKDF2 Key Derivation Pipeline](#72-pbkdf2-key-derivation-pipeline)
   - [Authentication & JWT Token Invalidation](#73-authentication--jwt-token-invalidation)
   - [Multi-Device Session Tracking & Remote Revocation](#74-multi-device-session-tracking--remote-revocation)
   - [Configurable Exponential Backoff (Brute-Force Protection)](#75-configurable-exponential-backoff-brute-force-protection)
   - [Pre-Encryption Multi-Stage File Upload Validation](#76-pre-encryption-multi-stage-file-upload-validation)
   - [Immutable Audit Logging](#77-immutable-audit-logging)
8. [Trade Ledger & Liquidation Service](#8-trade-ledger--liquidation-service)
9. [Macroeconomic Stress Simulator & Analytics](#9-macroeconomic-stress-simulator--analytics)
10. [Smart Alerts & Automated Threshold Monitoring](#10-smart-alerts--automated-threshold-monitoring)
11. [Document Vault & Heirloom Photo Gallery](#11-document-vault--heirloom-photo-gallery)
12. [Financial Reporting, Exports & Backup Engine](#12-financial-reporting-exports--backup-engine)
    - [ReportLab PDF Wealth Portfolio Statements](#121-reportlab-pdf-wealth-portfolio-statements)
    - [Excel & CSV Financial Exports](#122-excel--csv-financial-exports)
    - [Client-Encrypted .vault Backup & Disaster Recovery](#123-client-encrypted-vault-backup--disaster-recovery)
13. [Android Native APK & Progressive Web App (PWA)](#13-android-native-apk--progressive-web-app-pwa)
14. [Relational Database Schema & Migration Matrix](#14-relational-database-schema--migration-matrix)
15. [Exhaustive REST API Reference](#15-exhaustive-rest-api-reference)
16. [Developer Quickstart & Operational Runbook](#16-developer-quickstart--operational-runbook)

---

## 1. Executive Overview & System Purpose

**AssetVault** is an enterprise-grade, privacy-first portfolio management and real-time valuation platform tailored specifically for **physical luxury and precious assets**:
* **Precious Bullion**: Physical Gold, Silver, Platinum (bars, minted coins, ingots).
* **Heirloom & Fine Jewellery**: 22K/18K/14K hallmarked ornaments, bridal sets, bangles, necklaces.
* **Certified Gemstones**: Loose and mounted diamonds evaluated under GIA/IGI 4Cs grading benchmarks.
* **Digital Gold & Sovereign Assets**: Sovereign Gold Bonds (SGB), 24K Digital Gold, and Gold ETFs.
* **Luxury Watches & Collectibles**: Horological timepieces, rare coins, and antiquity heirlooms.

Unlike traditional stock or fiat trackers, physical luxury assets present unique challenges:
1. **Dynamic Purity Variance**: Purity scales across carats (24K, 22K, 18K, 14K, 10K) and millesimal fineness (999, 925, 950, 900).
2. **Landed Tariff & Domestic Tax Structures**: Global spot commodity prices do not match retail shop/jeweller replacement costs because of import tariffs, GST, and domestic retail premiums.
3. **Appraisal & Custody Verification**: Physical assets need certificate custody, assay deeds, and tamper-proof provenance tracking.
4. **Extreme Privacy Requirement**: Wealth holders demand Zero-Knowledge security where unencrypted holdings, valuations, and serial numbers are never readable by server hosts or third-party databases.

---

## 2. High-Level Architecture & Technology Stack

AssetVault follows a decoupled, resilient architecture featuring a Flask micro-framework backend, a SQLite relational engine with versioned migrations, a vanilla ES6+ Single-Page Application (SPA) frontend, and a native Android wrapper.

```
+------------------------------------------------------------------------------------+
|                                CLIENT APPLICATION                                  |
|  Vanilla ES6+ SPA (Components: Dashboard, Assets, Valuation, Alerts, Vault)       |
|  Web Crypto API (AES-256-GCM + PBKDF2 100k) | Chart.js 4.4 | Lucide Icons         |
|  Android Native APK (WebView, FileProvider Camera, SwipeRefresh) / Installable PWA|
+------------------------------------------+-----------------------------------------+
                                           | HTTPS REST + Bearer JWT + Encrypted Data
+------------------------------------------v-----------------------------------------+
|                                FLASK BACKEND ENGINE                                |
|  Routing & Input Validation (app.py, validator.py)                                 |
|  Configurable Rate Limiter & Exponential Backoff (rate_limiter.py)                 |
|  Services Layer:                                                                   |
|    - Valuation Engine (valuation_engine.py)                                        |
|    - Multi-Tier Market Feeds (market_data_service.py)                              |
|    - Trade Ledger & Lifecycle (transaction_service.py)                             |
|    - Macro Stress Simulator (simulator_service.py)                                 |
|    - File & Security Validators (file_validator.py)                                |
|    - ReportLab PDF & Excel Generators (report_service.py)                          |
+------------------------------------------+-----------------------------------------+
                                           | SQLite Foreign Keys + Indexed Queries
+------------------------------------------v-----------------------------------------+
|                        SQLITE PERSISTENCE & MIGRATIONS                             |
|  Tables: users, assets, asset_valuations, transactions, documents, alerts,         |
|          market_rates, market_rate_history, portfolio_goals, user_sessions, audit  |
+------------------------------------------------------------------------------------+
```

### Stack Breakdown:
* **Backend Runtime**: Python 3.10+ / Flask 3.0+
* **Database**: SQLite3 with WAL mode, foreign keys, and 7 ordered schema migrations.
* **Cryptography**: W3C Web Cryptography API (`crypto.subtle`) for client-side zero-knowledge encryption; Python `hashlib` (PBKDF2-HMAC-SHA256) for server-side auth password hashing.
* **Frontend**: Vanilla ES6+ Javascript (no heavy frameworks for maximum speed, security, and zero bundle-vulnerabilities), CSS3 Custom Variables (Luxury Onyx/Gold aesthetic), Chart.js 4.4.
* **Document Engine**: ReportLab 4.0+ (Dynamic PDF appraisal certificates and wealth statements), openpyxl (Excel exports).
* **Mobile Runtime**: Android Native Kotlin APK (API 34, AndroidX WebKit, Camera FileProvider) + PWA WebAPK manifest.

---

## 3. Live Market Rates & Valuation Engine

The market engine (`backend/services/market_data_service.py`) ensures AssetVault displays continuous, authentic commodity rates for all precious metals and certified solitaire benchmarks.

### 3.1 3-Tier Live Market Synchronization
When `sync_live_market_rates()` executes at application startup or via `/api/market-rates/sync`, it executes the following tiered fallback:

```
                  +-----------------------------------+
                  | Trigger: sync_live_market_rates() |
                  +-----------------+-----------------+
                                    |
                     Has API Key configured in .env?
                                    |
                    +---------------+---------------+
                    | YES                           | NO
                    v                               v
       +-------------------------+      +-------------------------+
       | Tier 1: MetalpriceAPI   |      | Tier 3: Zero-Config     |
       | base=INR or base=USD    |      | Public Exchange Feed    |
       +------------+------------+      | (COMEX / NYMEX Spot via |
                    |                   |  Yahoo Finance API)     |
           Success? |                   +------------+------------+
          +---------+---------+                      |
          | YES               | NO          Success? |
          v                   v             +--------+--------+
    [Save to DB]     +------------------+   | YES             | NO
                     | Tier 2: GoldAPI  |   v                 v
                     | x-access-token   | [Save to DB] [Retain Cached DB Rates]
                     +--------+---------+
                              |
                     Success? |
                    +---------+---------+
                    | YES               | NO
                    v                   v
              [Save to DB]   [Fallback to Tier 3]
```

1. **Tier 1 — MetalpriceAPI**:
   - Primary endpoint: `https://api.metalpriceapi.com/v1/latest?api_key={key}&base=INR&currencies=XAU,XAG,XPT`
   - Free-tier fallback: If `base=INR` is restricted to paid tiers, it automatically falls back to `base=USD&currencies=XAU,XAG,XPT,INR` and converts using real-time USD/INR spot exchange.
2. **Tier 2 — GoldAPI.io**:
   - Secondary paid/developer fallback using `https://www.goldapi.io/api/XAU/INR` with `x-access-token`.
3. **Tier 3 — Zero-Config Public Commodity Feeds (Default)**:
   - When no external paid API key is present, AssetVault automatically pulls real-time market spot data directly from public commodity exchanges:
     - Gold: `GC=F` (COMEX Gold Futures Benchmark)
     - Silver: `SI=F` (COMEX Silver Futures Benchmark)
     - Platinum: `PL=F` (NYMEX Platinum Benchmark)
     - Currency: `USDINR=X` (USD to INR Live Forex Rate)

### 3.2 Indian Landed Duty, Tax & Domestic Benchmark Formula
Global spot commodity rates are quoted in US Dollars per Troy Ounce ($/oz) under international customs bond. Indian domestic retail prices (such as IBJA - *India Bullion and Jewellers Association* benchmarks) reflect import tariffs, taxes, and refining premiums.

AssetVault implements the exact statutory conversion formula in [backend/config.py](file:///c:/Users/khada/assetvault/backend/config.py#L67-L72):

$$\text{Troy Ounce to Grams} = 31.1034768\text{ g}$$

$$\text{Gross International Cost per Gram} = \frac{\text{Spot Price (USD/oz)} \times \text{USDINR Exchange Rate}}{31.1034768}$$

$$\text{APPLICATION\_ESTIMATION\_FACTOR} = 1.0 + \text{Customs Duty}(0.06) + \text{GST}(0.03) + \text{Domestic Premium}(0.02) = 1.11$$

$$\text{Domestic 24K Retail Benchmark (INR/g)} = \text{Gross International Cost per Gram} \times 1.11$$

### 3.3 Precious Metal Purity Calibration
The 24 Karat gold rate acts as the baseline. Lower purities and alloys are derived proportionally via certified fineness ratios (`PURITY_FACTORS`):

| Metal & Purity Code | Hallmarked Fineness | Multiplier Formula | Description |
| :--- | :--- | :--- | :--- |
| **GOLD_24K** | 999.0 / 1000 | $1.0000$ | Pure fine gold bars and sovereign mint coins |
| **GOLD_22K** | 916.7 / 1000 | $\text{Rate}_{24K} \times 0.9167$ | Standard Indian bridal jewellery & bangles |
| **GOLD_18K** | 750.0 / 1000 | $\text{Rate}_{24K} \times 0.7500$ | Diamond jewellery & modern western settings |
| **GOLD_14K** | 583.3 / 1000 | $\text{Rate}_{24K} \times 0.5833$ | High-durability contemporary jewelry |
| **GOLD_10K** | 416.7 / 1000 | $\text{Rate}_{24K} \times 0.4167$ | Everyday wear jewellery |
| **SILVER_999** | 999.0 / 1000 | $1.0000$ | Fine silver bullion bars & puja coins |
| **SILVER_925** | 925.0 / 1000 | $\text{Rate}_{999} \times 0.9250$ | Sterling silver silverware & luxury ornaments |
| **PLATINUM_950**| 950.0 / 1000 | $1.0000$ | Standard luxury platinum engagement bands |
| **PLATINUM_900**| 900.0 / 1000 | $\text{Rate}_{950} \times (0.90 / 0.95)$ | Vintage platinum heirlooms |

### 3.4 GIA 4Cs Certified Diamond Valuation Engine
AssetVault includes an algorithmic pricing engine for certified solitaire diamonds based on the **Gemological Institute of America (GIA)** 4Cs grading standard:
* **Carat Weight**: Exponential weight-multiplier curve (larger diamonds demand non-linear premiums).
* **Color Grade**: Multipliers scaled from colorless **D** down to faint **J**:
  - D (1.30x), E (1.20x), F (1.10x), G (1.00x - Baseline), H (0.90x), I (0.80x), J (0.70x).
* **Clarity Grade**: Multipliers scaled from Flawless **FL** down to Included **I1**:
  - FL/IF (1.40x), VVS1 (1.25x), VVS2 (1.15x), VS1 (1.05x), VS2 (0.95x), SI1 (0.80x), SI2 (0.70x), I1 (0.55x).
* **Cut Grade**: Excellent (1.10x), Very Good (1.00x), Good (0.90x), Fair (0.75x).

### 3.5 Market Session Tracking & Historical Trends
* **COMEX / NYMEX Market Hours**: Automatically detects whether global commodity exchanges are active or in weekend settlement mode (closes Friday 21:00 UTC, reopens Sunday 22:00 UTC).
* **30-Day True Daily History**: Tracks real historical closing rates in the `market_rate_history` table for 7D, 30D, 90D, and 1Y multi-line Chart.js trajectory graphs.

---

## 4. Portfolio Valuation & Financial Math

Every asset in AssetVault is evaluated in real-time by [backend/services/valuation_engine.py](file:///c:/Users/khada/assetvault/backend/services/valuation_engine.py):

### Key Financial Calculations:
1. **Pure Metal Net Weight**:
   $$\text{Pure Weight (g)} = \text{Net Weight} \times \text{Purity Factor}$$
2. **Current Melt Value**:
   $$\text{Melt Value} = \text{Pure Weight (g)} \times \text{Applicable Market Rate per Gram}$$
3. **Current Market Valuation (Including Making / Stone Premiums)**:
   $$\text{Current Market Value} = \text{Melt Value} + \text{Diamond Valuation} + \text{Gemstone Value} + (\text{Acquisition Making Charges} \times 0.60)$$
   *(Note: Making charges are discounted to 60% for conservative liquidation resale modeling).*
4. **Unrealized Absolute Gain/Loss**:
   $$\text{Profit / Loss} = \text{Current Market Value} - \text{Total Purchase Price}$$
5. **Return on Investment (ROI %)**:
   $$\text{ROI (\%)} = \left( \frac{\text{Profit / Loss}}{\text{Total Purchase Price}} \right) \times 100$$
6. **Portfolio Aggregation**:
   Summation of all active assets produces `total_portfolio_value`, `total_acquisition_cost`, `total_unrealized_profit`, and `overall_portfolio_roi`.

---

## 5. Asset Holdings & Lifecycle Management

### 5.1 Supported Categories & Hallmark Standards
Assets are cataloged into five native luxury categories:
1. **Precious Metals**: Bullion, coins, minted bars, MMTC-PAMP ingots.
2. **Jewellery**: Traditional necklaces, temple jewelry, wedding bangles, rings, earrings.
3. **Digital Gold & ETFs**: Sovereign Gold Bonds (SGB), DigiGold custody deeds, Gold Exchange Traded Funds.
4. **Diamonds & Solitaires**: GIA/IGI certified solitaire rings, studs, tennis bracelets.
5. **Luxury Watches & Collectibles**: Horology pieces (Rolex, Patek Philippe, Omega), antique coins.

### 5.2 Asset Lifecycle States
To model authentic wealth ownership, assets transition through distinct lifecycle statuses:
* **ACTIVE**: In active personal possession or everyday wear.
* **IN_VAULT**: Stored securely in a bank safe deposit locker or private home vault.
* **PLEDGED**: Collateralized for short-term liquidity or gold loans.
* **ON_LOAN**: Entrusted to relatives, exhibitions, or restoration workshops.
* **SOLD**: Liquidated in the trade ledger (retains historical tax audit trail).
* **ARCHIVED**: Soft-deleted or decommissioned from portfolio calculations.

### 5.3 Smart Duplicate Detection
To prevent accidental double-counting of wealth, the `/api/assets/check-duplicate` endpoint evaluates incoming additions against existing records using:
* Matching Hallmark Serial / Inscription Number (e.g. BIS Hallmarking HUID, PAMP serial).
* Matching Asset Name + Metal + Purity + Net Weight within $\pm 0.05\text{ grams}$.

### 5.4 Batch Import & Validation Engine
Located in [backend/services/import_service.py](file:///c:/Users/khada/assetvault/backend/services/import_service.py):
* Accepts **CSV** and **Excel (.xlsx)** spreadsheets.
* **Dry-Run Validation Preview**: Checks columns, parses purity codes, validates numeric positive weights, and highlights rows with missing fields *before* committing.
* **Transactional Ingestion**: All validated rows commit in a single database transaction, recording audit log entries automatically.

---

## 6. QR Verification & Public Appraisal Certificates

AssetVault enables wealth holders to prove asset authenticity to insurers, jewellers, or buyers without exposing their entire private account:

```
[Asset Record] ---> Generates Cryptographic URL-Safe Token (secrets.token_urlsafe(24))
                                      |
                                      v
              [Public URL: /api/verify/certificate/<token>]
                                      |
                     User's QR Privacy Settings Check
                                      |
             +------------------------+------------------------+
             | public_certificate_verification = 1             | public_certificate_verification = 0
             v                                                 v
   [Renders Verified Certificate]                  [HTTP 403 Forbidden: "Private Asset"]
   - Asset Name & Category
   - Metal, Purity & Weight
   - Hallmark / Certificate Token
   - Owner Name (ONLY IF public_owner_name = 1)
```

### Privacy Controls:
Located in `User Profile & Privacy Settings`:
1. `public_certificate_verification` (0 or 1): When disabled, certificate QR codes return `403 Forbidden`.
2. `public_owner_name` (0 or 1): When disabled, the owner's legal identity is redacted as `CONFIDENTIAL PRIVACY-PROTECTED OWNER`, showing only physical hallmark specs.

---

## 7. Security, Cryptography & Zero-Knowledge Architecture

AssetVault is built from the ground up on the principle of **Zero-Knowledge Privacy**.

### 7.1 Client-Side AES-256-GCM Zero-Knowledge Encryption
Located in [static/js/crypto.js](file:///c:/Users/khada/assetvault/static/js/crypto.js):
* **Cipher**: Advanced Encryption Standard in Galois/Counter Mode (**AES-256-GCM**).
* **Authenticity & Integrity**: Every encryption operation produces a 128-bit authentication tag embedded in the cipher payload to prevent ciphertext tampering.
* **Initialization Vector (IV)**: A cryptographically secure 12-byte (96-bit) random IV is generated for every single record using `window.crypto.getRandomValues(new Uint8Array(12))`. IVs are never reused.
* **Zero-Knowledge Property**: The secret encryption key is held only in the browser's ephemeral memory. The raw plaintext asset details (serial numbers, purchase price, jeweller notes) are encrypted *before* HTTP transmission and stored in the database as `encrypted_data` and `iv`.

### 7.2 PBKDF2 Key Derivation Pipeline
* Master keys are derived from the user's master password using **PBKDF2** (Password-Based Key Derivation Function 2):
  * Hash Function: **HMAC-SHA-256**
  * Work Factor: **100,000 iterations**
  * Salt: Unique per-user cryptographic salt stored in `users.encryption_salt`
  * Key Length: **256 bits**
  * Exportability: Marked as `extractable: false` so browser extensions or XSS attacks cannot extract the raw key bytes.

### 7.3 Authentication & JWT Token Invalidation
* Server-side passwords are encrypted using PBKDF2-HMAC-SHA256 with constant-time verification (`hmac.compare_digest`).
* JSON Web Tokens (**JWT**) use HS256 with 72-hour expiration.
* **Instant Token Revocation**: Each user has a `token_version` column. When a password is changed or the user clicks "Logout from all devices", `token_version` is incremented. All existing JWTs across all phones, tablets, and PCs become invalid immediately.

### 7.4 Multi-Device Session Tracking & Remote Revocation
The database records every authenticated device in `user_sessions`:
* Captures: Browser, Operating System, Device Type (Mobile/Tablet/Desktop), IP address, and `last_active` timestamp.
* **Remote Session Revocation**: Users can view all logged-in devices in `Settings / Active Sessions` and remotely terminate suspicious sessions via `DELETE /api/auth/sessions/<session_id>` or `POST /api/auth/sessions/revoke-others`.

### 7.5 Configurable Exponential Backoff (Brute-Force Protection)
Located in [backend/services/rate_limiter.py](file:///c:/Users/khada/assetvault/backend/services/rate_limiter.py):
* Rather than a rigid lockout that locks genuine users out for hours, AssetVault enforces **Progressive Exponential Backoff**:
  $$\text{Delay (seconds)} = \min\left(\text{AUTH\_BACKOFF\_MAX}, \text{BASE} \times (\text{FACTOR})^{\text{Failures} - \text{THRESHOLD}}\right)$$
  *(Defaults: Threshold = 5 failures, Base = 2s, Factor = 2.0x, Max = 300s).*
* Failed attempts require the client to wait out the progressive penalty before the next attempt is evaluated.

### 7.6 Pre-Encryption Multi-Stage File Upload Validation
Located in [backend/services/file_validator.py](file:///c:/Users/khada/assetvault/backend/services/file_validator.py):
Before any file or image is encrypted or saved, it must pass 4 verification filters:
1. **File Extension Whitelist**: Only `.pdf`, `.png`, `.jpg`, `.jpeg`, `.webp`.
2. **File Size Guard**: Strict 10 MB ceiling (`MAX_CONTENT_LENGTH`).
3. **Magic Number MIME Sniffing**: Inspects the first 16 bytes of the binary header:
   - PDF: `%PDF-` (`0x25 0x50 0x44 0x46`)
   - PNG: `\x89PNG\r\n\x1a\n` (`0x89 0x50 0x4E 0x47`)
   - JPEG: `\xFF\xD8\xFF`
   - WebP: `RIFF....WEBP`
4. **Image Dimension Verification**: Decodes binary dimensions to prevent image pixel flood / decompression bombs (max width/height: 8000px).

### 7.7 Immutable Audit Logging
Every authentication attempt, asset creation, sale, document upload, and settings update writes an un-editable entry to the `audit_logs` table recording `user_id`, `action`, `entity`, `entity_id`, `ip_address`, and `created_at`.

---

## 8. Trade Ledger & Liquidation Service

Located in [backend/services/transaction_service.py](file:///c:/Users/khada/assetvault/backend/services/transaction_service.py):
* **Transaction Recording**: Tracks `PURCHASE`, `SALE`, `APPRAISAL`, `TRANSFER`, and `LIQUIDATION`.
* **Commercial Resale Deductions**:
  When selling an asset, physical jewellers and refiners apply standard trade deductions:
  * Jeweller Melting & Refining Deduction (typically 1% - 3%).
  * Making Charge Forfeiture.
  * Realized Capital Gains:
    $$\text{Realized Capital Gain} = \text{Net Sale Proceeds} - \text{Original Acquisition Cost}$$
* Upon sale, the asset is transitioned to `status = 'SOLD'` and preserved in the trade ledger for income tax and capital gains reporting.

---

## 9. Macroeconomic Stress Simulator & Analytics

Located in [backend/services/simulator_service.py](file:///c:/Users/khada/assetvault/backend/services/simulator_service.py):
The Macroeconomic Shock Simulator stress-tests the user's physical portfolio against adverse global economic events:

| Pre-Configured Macro Scenario | Metal & Currency Shocks Simulated |
| :--- | :--- |
| **High Inflation Surge (+12%)** | Gold $+28\%$, Silver $+35\%$, Platinum $+15\%$, INR $-8\%$ |
| **Global Recession & Bank Crisis** | Gold $+42\%$, Silver $+22\%$, Platinum $-10\%$, Diamonds $-15\%$ |
| **Commodity Super-Cycle** | Gold $+55\%$, Silver $+80\%$, Platinum $+45\%$ |
| **Currency Devaluation Event** | Domestic Gold $+30\%$, Silver $+30\%$, Forex $-25\%$ |
| **Liquidity Crunch & Market Crash** | Gold $-12\%$, Silver $-25\%$, Platinum $-30\%$, Diamonds $-35\%$ |

The simulator computes the simulated portfolio value, net dollar/rupee change, and resilience score, helping users balance their bullion vs jewelry exposure.

---

## 10. Smart Alerts & Automated Threshold Monitoring

Located in [backend/services/alert_service.py](file:///c:/Users/khada/assetvault/backend/services/alert_service.py):
* Allows users to configure autonomous price triggers:
  * **PRICE_TARGET**: Triggers when a metal (e.g. 24K Gold) crosses a specified threshold (`GREATER_THAN` or `LESS_THAN`).
  * **PORTFOLIO_MILESTONE**: Triggers when total net worth crosses an equity milestone.
* Alert evaluation runs dynamically against live market rates on every sync, updating alert badges and notifying users via UI banners.

---

## 11. Document Vault & Heirloom Photo Gallery

Located in [static/js/components/documents.js](file:///c:/Users/khada/assetvault/static/js/components/documents.js):
* Stores custody deeds, tax receipts, assay reports, and high-resolution jewellery photographs.
* **Photo Gallery Mode**: Features a luxury visual gallery with category filters:
  - `Hallmark & Assay Certificate`
  - `Original Tax Receipt / Invoice`
  - `GIA / IGI Gemstone Report`
  - `High-Res Macro Photography`
* **In-Browser Secure Decryption**: Encrypted files are decrypted in browser memory and served via secure Blob URLs (`URL.createObjectURL(blob)`), leaving no unencrypted temp files on disk.

---

## 12. Financial Reporting, Exports & Backup Engine

### 12.1 ReportLab PDF Wealth Portfolio Statements
Located in [backend/services/report_service.py](file:///c:/Users/khada/assetvault/backend/services/report_service.py):
* Generates a luxury, publication-quality **Wealth Valuation Certificate & Portfolio Statement**:
  * Formal Letterhead & Watermark styling.
  * Executive Wealth Summary & Asset Allocation breakdown.
  * Purity-calibrated inventory table with net pure weights and live market values.
  * Insurance Appraisal declaration for home lockers and bank vault underwriting.
  * QR Code linking directly to the asset's digital authenticity token.

### 12.2 Excel & CSV Financial Exports
* **Excel (.xlsx)**: Multi-tab styled workbook with summary statistics, asset ledger, and transaction history using `openpyxl`.
* **CSV Export**: Includes CSV injection protection (formula escapes for `=, +, -, @`).

### 12.3 Client-Encrypted .vault Backup & Disaster Recovery
* **Export (`/api/backup/export-vault-data`)**: Packages all user assets, valuations, transactions, documents, and settings into an encrypted `.vault` archive file.
* **Disaster Recovery Restore (`/api/backup/restore-vault-data`)**: Restores an entire account state from a `.vault` backup file on any clean instance.

---

## 13. Android Native APK & Progressive Web App (PWA)

Located in [android/](file:///c:/Users/khada/assetvault/android/):

### 13.1 Android Native APK Project
* **Language & SDK**: Kotlin, Android SDK API 34 (Android 14 ready), Gradle 8+.
* **Hardware Acceleration**: Enabled in `AndroidManifest.xml` for 60fps Chart.js canvas animations and luxury gold sheen gradients.
* **Native Camera FileProvider**: Implements `WebChromeClient.onShowFileChooser()` with Android `FileProvider` so users can capture gold hallmarks directly with the phone camera.
* **Swipe-to-Refresh**: Native `SwipeRefreshLayout` with custom gold progress accents.
* **Offline Detection**: Automatically catches connection drops and renders a native retry interface.

### 13.2 Progressive Web App (PWA) WebAPK
* Manifest configured in `static/manifest.json`.
* Instant installation on Android, iOS Safari, macOS, and Windows with standalone display mode and custom gold icons.

---

## 14. Relational Database Schema & Migration Matrix

Managed in [backend/database.py](file:///c:/Users/khada/assetvault/backend/database.py):

```
                        +----------------------+
                        |        users         |
                        |----------------------|
                        | id (PK)              |<--------------------+
                        | email (UNIQUE)       |                     |
                        | password_hash        |                     |
                        | token_version        |                     |
                        | encryption_salt      |                     |
                        +----------+-----------+                     |
                                   |                                 |
         +-------------------------+------------------------+        |
         |                         |                        |        |
         v                         v                        v        v
+------------------+     +-------------------+    +--------------------+
|      assets      |     |   transactions    |    |     documents      |
|------------------|     |-------------------|    |--------------------|
| id (PK)          |     | id (PK)           |    | id (PK)            |
| user_id (FK)     |     | user_id (FK)      |    | user_id (FK)       |
| asset_name       |     | asset_id (FK)     |    | asset_id (FK)      |
| metal, purity    |     | transaction_type  |    | file_name, mime    |
| weight, factor   |     | amount, realized  |    | is_encrypted       |
| cert_token (UQ)  |     +-------------------+    +--------------------+
+--------+---------+
         |
         v
+------------------+     +-------------------+    +--------------------+
| asset_valuations |     |   market_rates    |    | market_rate_history|
|------------------|     |-------------------|    |--------------------|
| id (PK)          |     | id (PK)           |    | id (PK)            |
| asset_id (FK)    |     | metal, purity     |    | metal, purity      |
| market_rate_used |     | rate_per_gram     |    | rate_per_gram      |
| estimated_value  |     | rate_date         |    | recorded_at        |
+------------------+     +-------------------+    +--------------------+
```

### Migration History:
1. `v1_baseline_schema`: Initial tables (`users`, `categories`, `market_rates`, `assets`, `asset_valuations`, `transactions`, `documents`, `alerts`, `audit_logs`).
2. `v2_auth_hardening`: Added `token_version`, `failed_logins`, and `locked_until` to `users`.
3. `v3_document_encryption_and_photos`: Added `is_encrypted`, `encryption_meta`, `mime_type`, and `photo_category` to `documents`.
4. `v4_secure_qr_certificates`: Added `certificate_token` with unique index `idx_assets_cert_token` to `assets`.
5. `v5_audit_and_indexes`: Added `ip_address` to `audit_logs` and 9 high-performance compound indexes.
6. `v6_privacy_and_audit_hardening`: Added `public_certificate_verification` and `public_owner_name` toggles to `users`.
7. `v7_user_sessions`: Added `user_sessions` table for multi-device management and remote session revocation.

---

## 15. Exhaustive REST API Reference

All requests to protected endpoints require `Authorization: Bearer <JWT_TOKEN>`.

### Authentication & Session Management
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/register` | None | Register new user account with initial PBKDF2 salt |
| `POST` | `/api/auth/login` | None | Authenticate credentials; enforces exponential backoff |
| `GET` | `/api/auth/demo-status`| None | Check whether sandbox demo mode is enabled |
| `POST` | `/api/auth/demo-login` | None | Instant one-click authentication for sandbox evaluation |
| `POST` | `/api/auth/change-password` | Bearer | Change master password & increment `token_version` |
| `GET` | `/api/auth/sessions` | Bearer | List all active device/browser sessions |
| `DELETE`| `/api/auth/sessions/<id>` | Bearer | Remotely terminate a specific session |
| `POST` | `/api/auth/sessions/revoke-others` | Bearer | Revoke all sessions except the current active one |
| `POST` | `/api/auth/logout` | Bearer | Invalidate current session |
| `POST` | `/api/auth/logout-all` | Bearer | Invalidate all sessions globally |
| `DELETE`| `/api/auth/delete-account` | Bearer | Permanently purge account, assets, documents, and logs |
| `GET` | `/api/auth/me` | Bearer | Get current user profile and target equity settings |
| `PUT` | `/api/auth/profile` | Bearer | Update base currency, target portfolio equity, and date |
| `PUT` | `/api/auth/qr-privacy` | Bearer | Toggle public certificate verification & owner name visibility |

### Market Rates & Valuation
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/market-rates` | Bearer | Fetch latest cached spot rates with market session status |
| `POST` | `/api/market-rates/sync` | Bearer | Trigger 3-tier live market sync (COMEX/NYMEX/APIs) |
| `GET` | `/api/market-rates/history` | Bearer | Query daily time-series historical rates (7D, 30D, 90D, 1Y) |

### Asset Management
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/assets` | Bearer | Retrieve all user assets with live valuations |
| `POST` | `/api/assets` | Bearer | Add new physical asset (supports encrypted zero-knowledge payload) |
| `GET` | `/api/assets/<id>` | Bearer | Retrieve specific asset details |
| `PUT` | `/api/assets/<id>` | Bearer | Update asset specifications |
| `DELETE`| `/api/assets/<id>` | Bearer | Remove asset from portfolio |
| `POST` | `/api/assets/check-duplicate` | Bearer | Check for potential duplicate hallmarks before adding |
| `POST` | `/api/assets/<id>/sell` | Bearer | Liquidate asset to trade ledger with melting deductions |
| `POST` | `/api/assets/<id>/status` | Bearer | Update lifecycle status (ACTIVE, IN_VAULT, PLEDGED, etc.) |
| `POST` | `/api/assets/import/preview` | Bearer | Dry-run validation of uploaded CSV/Excel spreadsheet |
| `POST` | `/api/assets/import/confirm` | Bearer | Commit validated batch rows to the database |
| `GET` | `/api/verify/certificate/<token>` | None | Public QR code verification endpoint for appraisal certificates |

### Trade Ledger & Analytics
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/portfolio/summary` | Bearer | Calculate portfolio aggregate equity, profit/loss, and ROI |
| `GET` | `/api/transactions` | Bearer | Retrieve trade history ledger with realized capital gains |
| `POST` | `/api/transactions` | Bearer | Record a manual purchase, sale, or appraisal event |
| `POST` | `/api/simulator/run` | Bearer | Execute macroeconomic stress test against customized shocks |

### Alerts & Thresholds
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/alerts` | Bearer | Fetch all configured user alerts and trigger states |
| `POST` | `/api/alerts` | Bearer | Create a new price target or milestone alert |
| `POST` | `/api/alerts/<id>/toggle` | Bearer | Enable or disable an existing alert |
| `DELETE`| `/api/alerts/<id>` | Bearer | Delete an alert |

### Document Vault & Heirlooms Gallery
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/documents` | Bearer | List all uploaded documents, certificates, and photos |
| `POST` | `/api/documents/upload` | Bearer | Upload document passing multi-stage MIME & magic byte validation |
| `GET` | `/api/documents/<id>/view` | Bearer | Stream document for in-browser decryption and viewing |
| `GET` | `/api/documents/<id>/download` | Bearer | Download raw document file |
| `DELETE`| `/api/documents/<id>` | Bearer | Delete document from vault |

### Reporting & Backups
| Method | Endpoint | Auth | Purpose |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/reports/generate-pdf` | Bearer | Generate formal ReportLab PDF wealth appraisal certificate |
| `POST` | `/api/reports/generate-excel` | Bearer | Export multi-sheet formatted Excel workbook |
| `POST` | `/api/reports/generate-csv` | Bearer | Export sanitized CSV spreadsheet |
| `GET` | `/api/backup/export-vault-data`| Bearer | Export full encrypted `.vault` disaster recovery archive |
| `POST` | `/api/backup/restore-vault-data`| Bearer | Restore portfolio state from encrypted `.vault` archive |
| `GET` | `/api/audit-logs` | Bearer | View audit log of all security and data operations |
| `GET` | `/api/health` | None | System uptime, DB connection, and memory health check |

---

## 16. Developer Quickstart & Operational Runbook

### Local Development Environment:
1. **Clone & Virtual Environment Setup**:
   ```bash
   git clone <repo-url>
   cd assetvault
   python -m venv .venv
   .venv\Scripts\activate   # Windows
   # source .venv/bin/activate # Linux/macOS
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Environment Configuration (`.env`)**:
   Create a `.env` file in the project root:
   ```env
   FLASK_ENV=development
   FLASK_DEBUG=1
   SECRET_KEY=dev-secret-key-replace-in-production
   JWT_SECRET_KEY=dev-jwt-key-replace-in-production
   MARKET_API_KEY=               # Optional: Leave blank for zero-config public feeds
   ALLOW_DEMO_LOGIN=1
   SEED_DEMO_DATA=1
   ```
4. **Initialize Database & Run Application**:
   ```bash
   python run.py
   ```
   Navigate to `http://127.0.0.1:5000` in your browser.

5. **Execute Test Suite**:
   ```bash
   python -m unittest backend/test_suite.py
   python backend/test_rate_limiting_and_validation.py
   python backend/test_file_upload_safety.py
   python backend/test_disaster_recovery.py
   python backend/test_performance.py
   ```

---
*End of AssetVault Master System Architecture & Feature Reference Guide.*
