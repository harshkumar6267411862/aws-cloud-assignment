# AWS Cloud Assignment — Multi-Team Report Processing Platform

This repository contains the deliverables for the AWS Cloud Assignment: Multi-Team Report Processing Platform. It implements the requirements up to the **Medium-Level Bonus Tasks** (as well as some Hard tasks like processing logs).

## Deliverables Included

1. **ER Diagram**: Located in `docs/ER_Diagram.md`
2. **Architecture Diagram**: Located in `docs/Architecture_Diagram.md`
3. **SQL Schema**: Located in `sql/schema.sql`
4. **Sample JOIN Queries**: Located in `sql/queries.sql`
5. **Backend Code (EC2+ALB target)**: Located in `backend/app.py`
6. **Lambda Code**: Located in `lambda/lambda_function.py`
7. **API Documentation**: Located in `docs/API_Documentation.md`

## Completed Requirements

### 1. Database Design (Junction Table)
- **Many-to-Many Relationship** between `employees` and `teams` via `employee_teams`.
- **SQL Queries** implemented using `JOIN` for multi-table relationships.

### 2. Backend APIs
- Built with Python (Flask) + psycopg2.
- Handles all Employee, Team, Mapping, and Report routes.

### 3. Medium Bonus Tasks
- **File Upload Validation**: The `/upload-report` API validates file extensions (only `.csv`, `.txt`, `.json`, `.pdf` allowed).
- **Use Presigned URLs**: The backend does NOT process large file uploads. It validates the request, generates a secure S3 Presigned URL, and returns it to the client for direct-to-S3 upload.

### 4. Lambda & EventBridge
- The `lambda_function.py` contains the code to fetch pending reports, read them from the S3 bucket, count the lines, update the RDS database status, and move the file from `/pending/` to `/processed/`.
- **Bonus**: It logs all successes and failures into the `report_processing_logs` table.

## How to Deploy / Test locally

1. **Start Database:**
   Ensure PostgreSQL is running. Execute `sql/schema.sql` to initialize tables.
2. **Setup Backend:**
   ```bash
   cd backend
   pip install -r requirements.txt
   export DB_HOST=localhost DB_NAME=postgres DB_USER=postgres DB_PASS=password
   export AWS_ACCESS_KEY_ID=... AWS_SECRET_ACCESS_KEY=...
   python app.py
   ```
3. **AWS Deployment:**
   - Deploy `app.py` onto an EC2 instance behind an ALB.
   - Deploy `lambda_function.py` as an AWS Lambda function with proper IAM Role (S3 read/write + RDS access).
   - Configure EventBridge cron: `cron(* * * * ? *)`
