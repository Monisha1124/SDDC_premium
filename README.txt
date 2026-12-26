SRI DANWANDHRI DENTAL CARE — PATIENT MANAGEMENT UPGRADE

WHAT IS INCLUDED
- Existing public clinic website, images, reviews, gallery and appointment booking retained.
- PostgreSQL support through DATABASE_URL; SQLite remains available for local development.
- Patient directory split into New Patients and Existing Patients.
- Classification rule: fewer than 3 completed visits = New; 3 or more completed visits = Existing.
- Patient document upload/download for X-rays, scans, prescriptions, reports, consent forms and other files.
- 15 MB upload limit and allowed formats PDF, PNG, JPG/JPEG, WEBP, DOC and DOCX.
- Existing visit-wise medical record and print pages retained.
- Responsive patient directory and document screens.
- SQLite-to-PostgreSQL migration script that is dry-run by default and never deletes the source.

IMPORTANT DATA AND DEPLOYMENT SAFETY
1. This ZIP is built from the uploaded SDDC_Gallery_Clear_Admin_Upload.zip backup. It does NOT contain the latest live Render database unless that backup was refreshed by you.
2. Never overwrite or delete your original database.db. Keep an extra offline copy before migration.
3. Render Free PostgreSQL expires after its stated trial period. It is for testing, not permanent patient records. Upgrade to a suitable paid database before relying on it for clinic operations.
4. Render's ordinary web-service filesystem is ephemeral. Patient documents must use a private S3-compatible object-storage bucket in production. The code supports S3-compatible storage using S3_BUCKET, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, S3_REGION and optional S3_ENDPOINT_URL. Do not store patient X-rays on the temporary app filesystem.
5. Do not deploy with the default admin password. Set ADMIN_USERNAME, ADMIN_PASSWORD and a long random SECRET_KEY in Render Environment. The current login fallback is for local testing only.
6. Configure private bucket access; do not make patient documents public. Restrict dashboard access to authorized clinic staff. Follow applicable Indian privacy, medical-record and consent requirements before real patient use.
7. No SMS integration is activated here.

RUN LOCALLY (WINDOWS POWERSHELL)
1. Extract the ZIP and open the folder containing app.py in VS Code.
2. python -m venv venv
3. .\venv\Scripts\Activate.ps1
4. python -m pip install -r requirements.txt
5. python app.py
6. Open http://127.0.0.1:5000
7. Admin login: username admin / password ChangeMe123! (local testing only; change before deployment).

LOCAL TEST DATABASE
If DATABASE_URL is not set, the app uses database.db in this folder. It creates the patient_documents table automatically.

POSTGRESQL SETUP
1. In Render, open the PostgreSQL database and copy its External Database URL. Keep it secret.
2. In the web service Environment, set DATABASE_URL to the database's INTERNAL URL (Render shows this in the Connect panel); also set SECRET_KEY, ADMIN_USERNAME and ADMIN_PASSWORD.
3. Deploy this code once so the app creates the required PostgreSQL tables.
4. On your own computer, use the database EXTERNAL URL for the migration session and set it in PowerShell:
   $env:DATABASE_URL = "PASTE_EXTERNAL_DATABASE_URL_HERE"
5. Run a dry run first:
   python migrate_sqlite_to_postgres.py
6. Confirm the destination is the NEW SDDC database and counts match your verified backup. Then run:
   python migrate_sqlite_to_postgres.py --apply
7. The source SQLite file is opened read-only and is never deleted. Reconcile row counts in PostgreSQL before switching clinic traffic.

FILE STORAGE (PRODUCTION)
Create a private S3-compatible bucket with access keys restricted to that bucket. Add the storage environment variables listed above to Render. Test upload and download while logged in. Do not expose object-storage keys in code or share them in screenshots.

TEST BEFORE LIVE USE
- Website loads and public appointment booking works.
- Admin login and logout work.
- Appointment statuses and visit records can be saved.
- Patient classification changes to Existing only after 3 completed visits.
- X-ray/PDF upload and private download work after setting S3 credentials.
- Existing reviews and gallery remain visible.
- Test on mobile widths and check all admin actions.

This package is a prepared implementation, not a claim that production data has already been migrated or that the live Render service has been updated. Test in a separate deployment before switching the clinic's live website.
