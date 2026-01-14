from automations.file_automation import clean_temp_files
from automations.web_automation import simulate_web_task

def main():
    print("Starting Workflow Automation Suite...")
    clean_temp_files("temp")
    simulate_web_task()
    print("Automation completed successfully.")

if __name__ == "__main__":
    main()
