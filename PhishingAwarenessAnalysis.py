
def analyze_email(sender, subject, body, links):
    """
    Analyzes an email and returns a threat verdict.
    Returns: (score, red_flags, verdict, action)
    """
    red_flags = []
    score = 0

    suspicious_domains = ["gmail.com", "yahoo.com", "hotmail.com", "outlook.com"]
    trusted_senders = ["company.com", "bank.com", "decodelabs.tech"]
    
    sender_domain = sender.split("@")[-1].lower() if "@" in sender else ""
    
    if any(domain in sender_domain for domain in suspicious_domains):
        red_flags.append("🚩 Red Flag 1: Sender uses a free/public email domain")
        score += 2

    urgent_keywords = [
        "urgent", "immediate", "action required", "verify now",
        "account suspended", "password expires", "click here",
        "winner", "congratulations", "free", "limited time"
    ]
    subject_lower = subject.lower()
    for keyword in urgent_keywords:
        if keyword in subject_lower:
            red_flags.append(f"🚩 Red Flag 2: Urgency keyword in subject → '{keyword}'")
            score += 2
            break

    phishing_body_keywords = [
        "verify your account", "click the link below", "update your password",
        "confirm your identity", "suspend", "wire transfer", "send money",
        "do not tell anyone", "bypass", "confidential", "immediately"
    ]
    body_lower = body.lower()
    for keyword in phishing_body_keywords:
        if keyword in body_lower:
            red_flags.append(f"🚩 Red Flag 3: Phishing keyword in body → '{keyword}'")
            score += 2
            break

    suspicious_link_patterns = [
        "bit.ly", "tinyurl", "login-update", "secure-verify",
        "account-alert", "http://",  # not https
        "-secure-", "-login-", "verify-now"
    ]
    for link in links:
        link_lower = link.lower()
        for pattern in suspicious_link_patterns:
            if pattern in link_lower:
                red_flags.append(f"🚩 Red Flag 4: Suspicious link detected → '{link}'")
                score += 3
                break

    big_brands = ["microsoft", "google", "paypal", "amazon", "apple", "facebook"]
    sender_lower = sender.lower()
    for brand in big_brands:
        if brand in sender_lower and brand not in sender_domain:
            red_flags.append(f"🚩 Red Flag 5: Brand impersonation → claims to be '{brand}' but domain doesn't match")
            score += 3
            break

    if score >= 6:
        verdict = "🔴 MALICIOUS"
        action = "Block Domain & Escalate to Security Team"
    elif score >= 3:
        verdict = "🟡 SUSPICIOUS"
        action = "Warn User — Do NOT click any links"
    else:
        verdict = "🟢 SAFE"
        action = "Close — No action needed"

    return score, red_flags, verdict, action


def print_report(email_name, sender, subject, body, links):
    print("=" * 55)
    print(f"📧 Email: {email_name}")
    print(f"   From:    {sender}")
    print(f"   Subject: {subject}")
    print("-" * 55)

    score, red_flags, verdict, action = analyze_email(sender, subject, body, links)

    if red_flags:
        print("⚠️  Red Flags Found:")
        for flag in red_flags:
            print(f"   {flag}")
    else:
        print("✅ No red flags detected.")

    print(f"\n   Threat Score : {score}")
    print(f"   Verdict      : {verdict}")
    print(f"   Action       : {action}")
    print("=" * 55)
    print()



print_report(
    email_name="Email #1 — Fake Microsoft Alert",
    sender="Microsoft Support <support@gmail.com>",
    subject="URGENT: Your Account Will Be Suspended",
    body="Please verify your account immediately. Click the link below to confirm your identity or your account will be suspended.",
    links=["http://microsoft-secure-login.com/verify-now"]
)

print_report(
    email_name="Email #2 — CEO Wire Transfer",
    sender="CEO John <john.ceo@executive-update.com>",
    subject="Immediate Action Required: Transfer Authorization",
    body="This is confidential. Do not tell anyone. I need you to wire transfer funds immediately. Bypass standard procedure.",
    links=[]
)

print_report(
    email_name="Email #3 — Normal Project Update",
    sender="Project Manager <sarah@company.com>",
    subject="Q3 Project Status Update",
    body="Hi team, please review the attached project status at your earliest convenience. No immediate action required.",
    links=["https://company.com/reports/q3"]
)