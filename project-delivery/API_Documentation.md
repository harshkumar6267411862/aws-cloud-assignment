# API Documentation

## Base URL
`http://<ALB-DNS-NAME>/`

---

## 1. Employee APIs

### Create Employee
- **URL**: `/employees`
- **Method**: `POST`
- **Body (JSON)**:
  ```json
  {
      "name": "John Doe",
      "email": "john.doe@example.com"
  }
  ```
- **Success Response**: `201 Created`

### Get All Employees
- **URL**: `/employees`
- **Method**: `GET`
- **Success Response**: `200 OK`
  ```json
  [
      {
          "id": 1,
          "name": "John Doe",
          "email": "john.doe@example.com"
      }
  ]
  ```

---

## 2. Team APIs

### Create Team
- **URL**: `/teams`
- **Method**: `POST`
- **Body (JSON)**:
  ```json
  {
      "team_name": "Analytics Team"
  }
  ```
- **Success Response**: `201 Created`

### Get All Teams
- **URL**: `/teams`
- **Method**: `GET`
- **Success Response**: `200 OK`

---

## 3. Employee-Team Mapping APIs (Junction Table)

### Add Employee to Team
- **URL**: `/teams/:teamId/employees/:employeeId`
- **Method**: `POST`
- **Success Response**: `201 Created`

### Get All Employees in a Team
- **URL**: `/teams/:teamId/employees`
- **Method**: `GET`
- **Success Response**: `200 OK`
  ```json
  [
      {
          "id": 1,
          "name": "John Doe",
          "email": "john.doe@example.com",
          "assigned_at": "2023-10-01T12:00:00"
      }
  ]
  ```

### Get All Teams for an Employee
- **URL**: `/employees/:employeeId/teams`
- **Method**: `GET`
- **Success Response**: `200 OK`

---

## 4. Report APIs

### Upload Report Metadata (Medium Bonus Task: File validation & Presigned URL)
- **URL**: `/upload-report`
- **Method**: `POST`
- **Body (JSON)**:
  ```json
  {
      "team_id": 1,
      "employee_id": 1,
      "file_name": "q3_report.csv"
  }
  ```
- **Success Response**: `201 Created`
  ```json
  {
      "message": "Report metadata stored. Please upload file using the presigned URL.",
      "report": {
          "id": 10,
          "team_id": 1,
          "s3_key": "team-1/pending/1696152345_q3_report.csv",
          "status": "pending"
      },
      "upload_url": "https://team-report-storage.s3.amazonaws.com/..."
  }
  ```
  *Note: Client should take `upload_url` and perform an HTTP PUT request with the raw file.*

### Get All Reports
- **URL**: `/reports`
- **Method**: `GET`
- **Success Response**: `200 OK`

### Get Reports by Team
- **URL**: `/teams/:teamId/reports`
- **Method**: `GET`
- **Success Response**: `200 OK`
