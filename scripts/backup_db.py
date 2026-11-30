import subprocess
import datetime
import os
import sys

# Database Configuration
CONTAINER_NAME = "my-postgres-db"
DB_USER = "devops_user"
DB_NAME = "devops_db"
BACKUP_DIR = "backups"

def create_backup():
    # 1. Backups folder එක නැත්නම් හදනවා
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
        print(f"📁 Created directory: {BACKUP_DIR}")

    # 2. අද වෙලාව අනුව Timestamp එක හදනවා
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_file = os.path.join(BACKUP_DIR, f"{DB_NAME}_{timestamp}.sql")

    print(f"🔄 Starting database backup for '{DB_NAME}'...")

    # 3. Docker container එක ඇතුලේ pg_dump run කරන command එක
    cmd = [
        "docker", "exec", "-t", CONTAINER_NAME,
        "pg_dump", "-U", DB_USER, "-d", DB_NAME
    ]

    try:
        with open(backup_file, "w", encoding="utf-8") as f:
            result = subprocess.run(cmd, stdout=f, stderr=subprocess.PIPE, text=True, check=True)

        # File size එක ගන්නවා
        file_size_bytes = os.path.getsize(backup_file)
        file_size_kb = file_size_bytes / 1024

        print(f"✅ SUCCESS: Database backup created successfully!")
        print(f"📦 Backup File: {backup_file}")
        print(f"📊 File Size: {file_size_kb:.2f} KB")
        return 0

    except subprocess.CalledProcessError as e:
        print(f"❌ ERROR: Backup failed!")
        print(f"Details: {e.stderr}")
        # Fail උනොත් හිස් file එක delete කරනවා
        if os.path.exists(backup_file):
            os.remove(backup_file)
        return 1

if __name__ == "__main__":
    exit_code = create_backup()
    sys.exit(exit_code)