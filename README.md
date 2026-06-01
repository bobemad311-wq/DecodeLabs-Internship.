🛡️ DecodeLabs Cybersecurity Internship 2026
Intern: Bavly Emad
Track: Cyber Security
Organization: DecodeLabs

 Project Overview
This repository contains the completed projects for the DecodeLabs Cybersecurity Industrial Training Program, Batch 2026. Each project builds on core security concepts — from data protection to threat detection.

 Project 1 — Password Strength Checker
Goal: Analyze user-input passwords and classify their strength.
Key Skills: Input validation, string analysis, security logic
How to Run:
python password_checker.py

 Project 2 — Basic Encryption & Decryption (Caesar Cipher)
Goal: Implement a Caesar Cipher to encrypt and decrypt user text using a custom shift key.
How it works:

User enters a message and a shift key (1–25)
The program encrypts using: E(x) = (x + n) % 26
Decryption reverses the shift: D(x) = (x - n) % 26
Both encrypted and decrypted outputs are displayed

Key Skills: ASCII logic, modular arithmetic, symmetric encryption
How to Run:
python caesar_cipher.py
Example:
Input:     Hello DecodeLabs | Shift: 3
Encrypted: Khoor GhfrghoDevv
Decrypted: Hello DecodeLabs

 Project 3 — Phishing Awareness Analyzer
Goal: Analyze sample emails and classify them as Safe, Suspicious, or Malicious using a rule-based threat scoring system.
How it works:

Checks sender domain for impersonation
Scans subject and body for urgency/phishing keywords
Detects suspicious links and brand spoofing
Assigns a threat score and delivers a verdict with recommended action

Verdict System:
Score 0-2 → 🟢 Safe → Action: Close
Score 3-5 → 🟡 Suspicious → Action: Warn User
Score 6+ → 🔴 Malicious → Action: Block & Escalate
Key Skills: Threat analysis, keyword detection, decision logic
How to Run:
python phishing_analyzer.py

Key Concepts Learned

Symmetric encryption and modular arithmetic
ASCII-based character manipulation
Phishing attack types: Mass, Spear, Whaling, Smishing, Vishing
Social engineering triggers: Urgency, Authority, Fear
Email red flags: domain spoofing, typosquatting, suspicious links
Triage methodology: Pause, Verify, Report


Requirements

Python 3.x
No external libraries needed — pure Python


Built with 💙 as part of the DecodeLabs Industrial Training Program | Batch 2026
