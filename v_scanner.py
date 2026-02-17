import os

print("--- स्मार्ट सुरक्षा (Vulnerability) स्कैनर ---")

# 1. Google की मदद से नेटवर्क चेक करना
target = "google.com"
print(f"[+] {target} की सुरक्षा जांची जा रही है...")

# 2. 'Vulnerable' पोर्ट्स की खोज (जैसे 80, 443, 21)
# हम Nmap के 'Scripting Engine' का एक छोटा हिस्सा इस्तेमाल करेंगे
os.system(f"nmap -F --open {target} > v_report.txt")

print("\n[!] जांच पूरी हुई। रिपोर्ट 'v_report.txt' में देखें।")

