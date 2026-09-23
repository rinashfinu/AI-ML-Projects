emails = [" Riya@gmail.com ", "ARUN@GMAIL.COM"]

cleaned_emails = []

for email in emails:
    email = email.strip().lower()
    cleaned_emails.append(email)

print(cleaned_emails)

