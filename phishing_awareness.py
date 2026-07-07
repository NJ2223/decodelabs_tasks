message = input("Paste the email or message:\n").lower()

keywords = [
    "urgent",
    "click here",
    "verify",
    "password",
    "bank",
    "account",
    "login",
    "otp",
    "winner",
    "prize",
    "free",
    "http",
    "https"
]

red_flags = []

for word in keywords:
    if word in message:
        red_flags.append(word)

print("\n--- Phishing Analysis Report ---")

if red_flags:
    print("⚠️ This message may be a phishing attempt.")
    print("\nRed Flags Found:")
    for flag in red_flags:
        print("-", flag)
    print("\nReason:")
    print("The message contains suspicious words or links that are commonly used in phishing attacks.")
else:
    print("✅ No obvious phishing indicators found.")