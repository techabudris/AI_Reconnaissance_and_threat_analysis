import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

# Expanded Training Data
data = {
    'text': [
        # --- HIGH RISK (Label 2) ---
        "vulnerable to Heartbleed CVE-2014-0160",
        "anonymous ftp login allowed",
        "root shell access granted",
        "telnetd 2.0 cleartext password vulnerability",
        "Samba 3.0.20-Debian Remote Code Execution",
        "VNC server: Password disabled or weak",
        "SQL Injection found in parameter",
        "EternalBlue SMBv1 exploit detected CVE-2017-0144",
        "unauthenticated admin access to dashboard",
        "Metasploitable root shell /bin/sh",
        "ProFTPD 1.3.1 Backdoor Command Execution",
        "Remote Management Service enabled without auth",
        
        # --- MEDIUM RISK (Label 1) ---
        "X-Frame-Options header missing (clickjacking)",
        "Apache/2.2.8 (Ubuntu) DAV/2 mod_ssl/2.2.8",
        "PHP/5.2.4-2ubuntu5.10 with Suhosin-Patch",
        "Server: nginx/1.10.3 (Ubuntu) version disclosure",
        "SSL certificate expired or using weak cipher",
        "Directory indexing enabled /var/www/html/",
        "X-Content-Type-Options header not set",
        "OpenSSH 4.7p1 Debian 8ubuntu1 (protocol 2.0)",
        "MySQL 5.0.51a-3ubuntu5 detected",
        
        # --- LOW RISK (Label 0) ---
        "Port 80 open http nginx/1.18.0 (Ubuntu)",
        "Host is up (0.001s latency)",
        "Strict-Transport-Security: max-age=31536000",
        "SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.1",
        "No vulnerabilities found in scanning headers",
        "Standard security headers present",
        "ICMP echo reply received",
        "Connection closed by foreign host (normal)",
        "Nmap scan report for target",
        "Service detection performed successfully"
    ],
    'label': [
        2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2,  # High
        1, 1, 1, 1, 1, 1, 1, 1, 1,           # Medium
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0            # Low
    ]
}

df = pd.DataFrame(data)

# Improved ML Pipeline
# ngram_range=(1, 3) allows the AI to understand phrases like "anonymous ftp login"
model = Pipeline([
    ('tfidf', TfidfVectorizer(ngram_range=(1, 3), stop_words='english')),
    ('clf', RandomForestClassifier(n_estimators=200, random_state=42))
])

print("[*] Training Professional Security Model...")
model.fit(df['text'], df['label'])

# Save the updated model
joblib.dump(model, 'security_model.pkl')
print("[+] Model updated successfully with expanded intelligence.")
