# Architecture Diagram

```mermaid
flowchart TD
    User([User / Employee])
    
    subgraph S3 [Amazon S3]
        S3Bucket[(team-report-storage)]
    end
    
    subgraph VPC [AWS Cloud (VPC)]
        ALB[Application Load Balancer]
        
        subgraph EC2 [EC2 Instances]
            Backend[Node.js / Python API Backend]
        end
        
        subgraph RDS_DB [Amazon RDS (PostgreSQL)]
            RDS[(Relational Database)]
        end
        
        subgraph Serverless [Serverless & Events]
            EventBridge((EventBridge Cron))
            Lambda[daily-team-report-processor Lambda]
        end
    end

    User -- "Upload/Download APIs (HTTP)" --> ALB
    ALB -- "Routes Traffic" --> Backend
    Backend -- "SQL Queries" --> RDS
    Backend -- "Generates Presigned URLs" --> S3Bucket
    User -- "Direct File Upload" --> S3Bucket

    EventBridge -- "Triggers every 1 minute" --> Lambda
    Lambda -- "Fetches Pending Reports" --> RDS
    Lambda -- "Reads & Moves Files" --> S3Bucket
    Lambda -- "Updates Status & Logs" --> RDS
```
