import os

print("--- AI सुरक्षा विश्लेषक (Security Analyser) ---")

# 1. डेटा इकठ्ठा करना
print("[+] स्कैन डेटा पढ़ा जा रहा है...")
if os.path.exists("security_report.txt"):
    with open("security_report.txt", "r") as file:
        data = file.read()
    
    # 2. बुनियादी एआई लॉजिक (Analysis)
    if "open" in data:
        print("[!] चेतावनी: आपके सिस्टम में कुछ खुले दरवाज़े (Open Ports) मिले हैं!")
    else:
        print("[✔] बधाई हो! आपका सिस्टम अभी पूरी तरह बुलेटप्रूफ (Safe) है।")
else:
    print("[x] रिपोर्ट फाइल नहीं मिली। कृपया पहले 'adv_scan.py' चलाएं।")

