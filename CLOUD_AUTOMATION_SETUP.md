# RozgarOne — 100% Autonomous 24/7 Cloud Automation Setup (No Laptop Needed)

This setup uses **cron-job.org** (100% Free, No Credit Card Required) to wake up GitHub Actions every 15 minutes around the clock.

---

## 2-Minute Setup Steps:

1. Open **[cron-job.org](https://cron-job.org)** and click **Sign Up** (enter your email and set a password).
2. Go to **Dashboard** -> click **CREATE CRONJOB** (blue button).
3. Fill in the following exact details:

### Basic Details:
- **Title**: `RozgarOne Telegram Auto-Poster`
- **URL**: 
  ```text
  https://api.github.com/repos/nikhildswll-sys/bharat-job/actions/workflows/telegram_auto_poster.yml/dispatches
  ```
- **Execution Schedule**: Select **Every 15 minutes** (or Custom: `*/15 * * * *`).

---

### Advanced / Request Details (Click "Advanced"):
- **Request Method**: Select **POST**
- **Request Body**:
  ```json
  {"ref": "main"}
  ```

---

### Request Headers (Click "Add header"):
Add these 3 headers:

| Header Name (Key) | Header Value |
|---|---|
| `Authorization` | `Bearer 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` |
| `Accept` | `application/vnd.github.v3+json` |
| `User-Agent` | `CronJob/1.0` |

---

4. Click **Create** / **Save**.

---

## What Happens After This?
- Every 15 minutes, **cron-job.org** sends a lightweight cloud trigger to GitHub Actions.
- GitHub Actions runs for only **18 seconds** in the cloud.
- It posts the next top government job notice to `@rozgarone` and saves history.
- **Your laptop can remain completely shut down, off, or disconnected from WiFi 24/7/365.**
