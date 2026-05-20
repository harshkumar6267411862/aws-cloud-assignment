import os
import boto3
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

# Environment Variables
DB_HOST = os.environ.get('DB_HOST')
DB_NAME = os.environ.get('DB_NAME')
DB_USER = os.environ.get('DB_USER')
DB_PASS = os.environ.get('DB_PASS')
DB_PORT = os.environ.get('DB_PORT', '5432')
S3_BUCKET = os.environ.get('S3_BUCKET', 'team-report-storage')

s3_client = boto3.client('s3')

def get_db_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        port=DB_PORT
    )

def log_processing(cur, report_id, status, message):
    cur.execute("""
        INSERT INTO report_processing_logs (report_id, status, log_message)
        VALUES (%s, %s, %s)
    """, (report_id, status, message))

def lambda_handler(event, context):
    print("Starting daily-team-report-processor Lambda")
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # 1 & 2: Fetch all pending reports
        cur.execute("SELECT * FROM reports WHERE status = 'pending'")
        pending_reports = cur.fetchall()
        
        for report in pending_reports:
            report_id = report['id']
            old_s3_key = report['s3_key']
            
            try:
                # 3: Read file from S3
                response = s3_client.get_object(Bucket=S3_BUCKET, Key=old_s3_key)
                file_content = response['Body'].read().decode('utf-8')
                
                # 4: Count rows/lines
                line_count = len(file_content.strip().split('\n'))
                print(f"Report {report_id} has {line_count} lines.")
                
                # 6: Move file: pending -> processed
                # Replace '/pending/' with '/processed/' in the key
                new_s3_key = old_s3_key.replace('/pending/', '/processed/')
                
                # Copy object to new location
                s3_client.copy_object(
                    Bucket=S3_BUCKET,
                    CopySource={'Bucket': S3_BUCKET, 'Key': old_s3_key},
                    Key=new_s3_key
                )
                
                # Delete old object
                s3_client.delete_object(Bucket=S3_BUCKET, Key=old_s3_key)
                
                # 5: Update report status
                cur.execute("""
                    UPDATE reports 
                    SET status = 'processed', processed_at = %s, s3_key = %s 
                    WHERE id = %s
                """, (datetime.now(), new_s3_key, report_id))
                
                # Bonus: Store processing logs
                log_processing(cur, report_id, 'SUCCESS', f"Successfully processed {line_count} lines. Moved to {new_s3_key}")
                
            except Exception as e:
                print(f"Error processing report {report_id}: {str(e)}")
                # Update status to failed
                cur.execute("UPDATE reports SET status = 'failed' WHERE id = %s", (report_id,))
                
                # Bonus: Store processing logs in separate table
                log_processing(cur, report_id, 'FAILED', str(e))
                
        conn.commit()
        cur.close()
        
    except Exception as e:
        print(f"Database connection error: {str(e)}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()
            
    return {
        'statusCode': 200,
        'body': 'Processing completed successfully'
    }
