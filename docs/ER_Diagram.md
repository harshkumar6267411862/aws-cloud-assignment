# Entity-Relationship Diagram

```mermaid
erDiagram
    employees ||--o{ employee_teams : "assigned to"
    teams ||--o{ employee_teams : "has"
    teams ||--o{ reports : "owns"
    employees ||--o{ reports : "uploads"
    reports ||--o{ report_processing_logs : "has logs"

    employees {
        int id PK
        string name
        string email UK
    }

    teams {
        int id PK
        string team_name
    }

    employee_teams {
        int employee_id PK, FK
        int team_id PK, FK
        timestamp assigned_at
    }

    reports {
        int id PK
        int team_id FK
        int uploaded_by FK
        string file_name
        string s3_key
        string status
        timestamp uploaded_at
        timestamp processed_at
    }

    report_processing_logs {
        int id PK
        int report_id FK
        timestamp processed_at
        string status
        string log_message
    }
```
