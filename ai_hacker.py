import os

print("--- AI एथिकल हैकिंग असिस्टेंट ---")

# 1. रिपोर्ट पढ़ना
if os.path.exists("v_report.txt"):
    with open("v_report.txt", "r") as f:
        report = f.read()

    # 2. एआई विश्लेषण (AI Logic)
    print("[+] रिपोर्ट का विश्लेषण किया जा रहा है...")
    
    if "80/tcp open" in report:
        print("[!] चेतावनी: पोर्ट 80 खुला है! यह वेबसाइट 'Unencrypted' हो सकती है।")
    
    if "443/tcp open" in report:
        print("[✔] अच्छी खबर: पोर्ट 443 खुला है, मतलब डेटा सुरक्षित (Encrypted) है।")
        
    if "98 filtered" in report:
        print("[+] सूचना: इस सर्वर पर फायरवॉल सक्रिय है, घुसना मुश्किल है।")
else:
    print("[x] एरर: रिपोर्ट फाइल नहीं मिली!")

