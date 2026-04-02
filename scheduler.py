
import schedule
import time
import os
from datetime import datetime

def run_pipeline():
    print("Pipeline started at:", datetime.now())

    try:
        os.system("python retrain_model.py")
        print("Pipeline completed successfully")

        with open("scheduler_log.txt", "a") as file:
            file.write(f"{datetime.now()} - Success\n")

    except Exception as e:
        print("Pipeline failed:", e)

        with open("scheduler_log.txt", "a") as file:
            file.write(f"{datetime.now()} - Failed: {e}\n")

schedule.every().day.at("06:00").do(run_pipeline)

print("Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(60)
