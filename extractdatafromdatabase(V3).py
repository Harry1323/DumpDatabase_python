# import mysql.connector
# import subprocess
# import os
# from datetime import datetime
# import pytz
#
# # 1️ Database connection parameters (without specifying a database initially)
# db_config = {
#     "host": "127.0.0.1",
#     "port": 3306,
#     "user": "root",
#     "password": "Root"
# }
#
# # 2️ Destination folder for dump files
# destination_folder = r"C:\Users\user\OneDrive - Gold Coast IT Solutions Private limited\Mysql-dumps"
# os.makedirs(destination_folder, exist_ok=True)
#
# # 3️ Path to mysqldump executable (adjust based on your MySQL installation)
# mysqldump_path = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqldump.exe"
#
# # 4️ Get current date and time in IST for file naming (format: DDMMYYYY_HHMMSS)
# ist = pytz.timezone('Asia/Kolkata')
# current_datetime = datetime.now(ist).strftime("%d%m%Y_%H%M%S")  # e.g., 14082025_1302
#
# try:
#     # 5️ Verify mysqldump is accessible
#     if not os.path.isfile(mysqldump_path):
#         raise FileNotFoundError(f"mysqldump not found at: {mysqldump_path}")
#     result = subprocess.run([mysqldump_path, "--version"], capture_output=True, text=True)
#     print(f" Mysqldump version: {result.stdout.strip()}")
#
#     # 6️ Connect to MySQL without specifying a database
#     conn = mysql.connector.connect(**db_config)
#     print("Connected to MySQL server successfully!")
#     cursor = conn.cursor()
#
#     # 7️ Get all database names
#     cursor.execute("SHOW DATABASES")
#     databases = [db[0] for db in cursor.fetchall() if db[0] not in ('information_schema', 'performance_schema', 'mysql')]  # Exclude system databases
#     if not databases:
#         raise ValueError("No databases found!")
#     print(f"📋 Found databases: {databases}")
#
#     # 8️ Dump each database individually
#     for db_name in databases:
#         full_dump_file = os.path.join(destination_folder, f"{db_name}_{current_datetime}.sql")
#         mysqldump_cmd = [
#             mysqldump_path,
#             "--host", db_config["host"],
#             "--port", str(db_config["port"]),
#             "--user", db_config["user"],
#             f"--password={db_config['password']}",
#             "--routines",  # Include stored procedures and functions
#             "--events",    # Include events
#             "--triggers",  # Include triggers
#             "--set-gtid-purged=OFF",  # Disable GTID for compatibility
#             db_name
#         ]
#         with open(full_dump_file, "w", encoding="utf-8") as f:
#             result = subprocess.run(mysqldump_cmd, stdout=f, stderr=subprocess.PIPE, text=True, check=True)
#         print(f"✅ Exported database {db_name} to {full_dump_file}")
#
# except mysql.connector.Error as e:
#     print(f"❌ Database error: {e}")
# except subprocess.CalledProcessError as e:
#     print(f"❌ mysqldump error: {e.stderr}")
# except FileNotFoundError as e:
#     print(f"❌ File not found error: {e}")
# except Exception as e:
#     print(f"❌ General error: {e}")
# finally:
#     # 9️ Close database connection
#     if 'cursor' in locals():
#         cursor.close()
#     if 'conn' in locals() and conn.is_connected():
#         conn.close()
#         print("🔌 Database connection closed")
#
# print("🎉 Database dumps completed!")

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


import mysql.connector
import subprocess
import os
from datetime import datetime
import pytz

# 1️⃣ Database connection parameters (without specifying a database initially)
db_config = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "Root"
}

# 2️⃣ Destination folder for dump files
destination_folder = r"C:\Users\user\Desktop\upload_folder"
os.makedirs(destination_folder, exist_ok=True)

# 3️⃣ Path to mysqldump executable (adjust based on your MySQL installation)
mysqldump_path = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysqldump.exe"

# 4️⃣ Get current date and time in IST for file naming (format: DDMMYYYY_HHMMSS)
ist = pytz.timezone('Asia/Kolkata')
current_datetime = datetime.now(ist).strftime("%d%m%Y_%H%M%S")  # e.g., 14082025_1317

# 5️⃣ Set the target database
target_database = "demo"

try:
    # 6️⃣ Verify mysqldump is accessible
    if not os.path.isfile(mysqldump_path):
        raise FileNotFoundError(f"mysqldump not found at: {mysqldump_path}")
    result = subprocess.run([mysqldump_path, "--version"], capture_output=True, text=True)
    print(f"🔍 mysqldump version: {result.stdout.strip()}")

    # 7️⃣ Connect to MySQL without specifying a database
    conn = mysql.connector.connect(**db_config)
    print("🔗 Connected to MySQL server successfully!")
    cursor = conn.cursor()

    # 8️⃣ Verify the target database exists
    cursor.execute("SHOW DATABASES")
    databases = [db[0] for db in cursor.fetchall()]
    if target_database not in databases:
        raise ValueError(f"Database '{target_database}' not found!")
    print(f"📋 Found target database: {target_database}")

    # 9️⃣ Dump the target database
    full_dump_file = os.path.join(destination_folder, f"{target_database}_{current_datetime}.sql")
    mysqldump_cmd = [
        mysqldump_path,
        "--host", db_config["host"],
        "--port", str(db_config["port"]),
        "--user", db_config["user"],
        f"--password={db_config['password']}",
        "--routines",  # Include stored procedures and functions
        "--events",    # Include events
        "--triggers",  # Include triggers
        "--set-gtid-purged=OFF",  # Disable GTID for compatibility
        target_database
    ]
    with open(full_dump_file, "w", encoding="utf-8") as f:
        result = subprocess.run(mysqldump_cmd, stdout=f, stderr=subprocess.PIPE, text=True, check=True)
    print(f"✅ Exported database {target_database} to {full_dump_file}")

except mysql.connector.Error as e:
    print(f"❌ Database error: {e}")
except subprocess.CalledProcessError as e:
    print(f"❌ mysqldump error: {e.stderr}")
except FileNotFoundError as e:
    print(f"❌ File not found error: {e}")
except Exception as e:
    print(f"❌ General error: {e}")
finally:
    # 10️⃣ Close database connection
    if 'cursor' in locals():
        cursor.close()
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("🔌 Database connection closed")

print("🎉 Database dump completed!")