import schedule
import time
from datetime import datetime
from script import run_stock_job

def log(message):    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"
    print(log_message)   

def basic_job():    
    log("Running basic_job")

def run_safe_stock_job():   
    try:
        log("Starting stock job...")
        run_stock_job()
        log("Stock job completed successfully.")
    except Exception as e:
        log(f"❌ Error in stock job: {e}")

schedule.every().minute.do(basic_job)
schedule.every().minute.do(run_safe_stock_job)

log("Scheduler started. Waiting for jobs...")

while True:
    schedule.run_pending()
    time.sleep(1)