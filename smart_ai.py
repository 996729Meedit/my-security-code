import os

print("--- सेल्फ-लर्निंग एआई स्कैनर ---")

ip = "scanme.nmap.org"
print(f"[+] {ip} के लिए बेस्ट स्कैनिंग मोड चुना जा रहा है...")

# एआई लॉजिक: पहले चेक करो कि होस्ट ऑनलाइन है या नहीं
response = os.system(f"ping -c 1 {ip} > /dev/null")

if response == 0:
    print("[✔] होस्ट ऑनलाइन है! 'Version Detection' स्कैन शुरू किया जा रहा है...")
    os.system(f"nmap -sV {ip} > final_report.txt")
    print("[!] एडवांस रिपोर्ट 'final_report.txt' में सेव हो गई है।")
else:
    print("[x] होस्ट ऑफलाइन है। स्कैन रद्द किया गया।")

