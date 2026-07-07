import platform
import getpass
import subprocess

print("========== BASIC SECURITY AUDIT ==========\n")

# Operating System
print("Operating System :", platform.system())
print("Version          :", platform.version())
print("Machine          :", platform.machine())

# Current User
print("Current User     :", getpass.getuser())

print("\n---------- Firewall Status ----------")

try:
    result = subprocess.run(
        ["netsh", "advfirewall", "show", "allprofiles"],
        capture_output=True,
        text=True
    )

    if "ON" in result.stdout:
        print("Firewall Status  : ON")
    else:
        print("Firewall Status  : Check Manually")

except:
    print("Firewall Status  : Unable to Check")

print("\n---------- Security Suggestions ----------")

print("✔ Keep Firewall Enabled")
print("✔ Install Windows Updates")
print("✔ Use Strong Passwords")
print("✔ Enable Antivirus")
print("✔ Avoid Unknown Downloads")

print("\n========== AUDIT COMPLETED ==========")