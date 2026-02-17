import os
print("--- सुरक्षा जांच शुरू ---")
os.system("nmap -v localhost > security_report.txt")
print("[!] रिपोर्ट 'security_report.txt' में सेव हो गई है।")

