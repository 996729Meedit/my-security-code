import os

print("--- 🤖 एआई सुरक्षा बोट सक्रिय ---")

filename = "final_report.txt"

if os.path.exists(filename):
    with open(filename, "r") as f:
        report_data = f.read()

    print("[+] विश्लेषण शुरू...")
    
    # एआई आधारित सलाह (Rule-based AI)
    if "Apache httpd 2.4.7" in report_data:
        print("[!] अलर्ट: Apache 2.4.7 पुराना है! इसे अपडेट करने की सलाह दी जाती है।")
    
    if "OpenSSH 6.6.1p1" in report_data:
        print("[!] अलर्ट: SSH वर्ज़न में सुरक्षा कमियां हो सकती हैं।")
        
    if "Filtered" in report_data:
        print("[✔] अच्छी बात: फायरवॉल कुछ पोर्ट्स की रक्षा कर रहा है।")
else:
    print("[x] रिपोर्ट नहीं मिली! पहले 'smart_ai.py' चलाएं।")

