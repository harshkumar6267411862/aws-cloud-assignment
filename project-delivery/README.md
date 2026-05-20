# AWS Multi-Team Report Processing Platform — Project Delivery

This directory contains all the required deliverables for the submission of the AWS Cloud Assignment.

## 📁 Deliverables Checklist Mapping

| Deliverable | File Name / Path | Description |
| :--- | :--- | :--- |
| **1. ER Diagram** | [`ER_Diagram.md`](./ER_Diagram.md) | Markdown document containing the Mermaid ER Diagram for the database design. |
| **2. Architecture Diagram** | [`Architecture_Diagram.md`](./Architecture_Diagram.md) | Markdown document containing the Mermaid Architecture Diagram showing Route 53, ALB, EC2, S3, RDS, Lambda, and EventBridge flow. |
| **3. SQL Schema** | [`schema.sql`](./schema.sql) | DDL scripts for table structures, primary keys, foreign keys, and constraints (including the mandatory junction table `employee_teams`). |
| **4. Sample JOIN Queries** | [`queries.sql`](./queries.sql) | SQL scripts demonstrating mandatory queries: JOIN, Reverse JOIN, and Aggregation query (reports per team). |
| **5. API Documentation** | [`API_Documentation.md`](./API_Documentation.md) | Endpoint specifications, payload examples, and responses for all 9 APIs. |
| **6. Screenshots** | [`/screenshots`](./screenshots) | Folder containing visual evidence from the AWS Console. |

---

## 📸 Screenshots Index

All screenshots are stored in the [`./screenshots`](./screenshots) folder:

1. **S3 Bucket:** [`s3_bucket.png`](./screenshots/s3_bucket.png) — Showing the created bucket `team-report-storage-harsh` and objects structure.
2. **RDS Database:** [`rds_database.png`](./screenshots/rds_database.png) — Showing the active PostgreSQL `team-reports-db` instance in the AWS Console.
3. **Application Load Balancer (ALB):** [`load_balancer_alb.png`](./screenshots/load_balancer_alb.png) — Showing the provisioned ALB `api-alb` with target configurations.
4. **EC2 Instances:** [`ec2_instances.png`](./screenshots/ec2_instances.png) — Showing the active running EC2 instance hosting the API backend.
5. **Lambda Function:** [`lambda_function.png`](./screenshots/lambda_function.png) — Showing the deployed `daily-team-report-processor` Lambda function.
6. **CloudWatch Logs:** [`cloudwatch_logs.png`](./screenshots/cloudwatch_logs.png) — Visual proof of automated execution logs running every minute.
