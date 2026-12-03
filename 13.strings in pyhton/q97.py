"""
Q97: Email Validation
Take an email as input. Validate that it contains exactly one 
@ and at least one .. Print "Valid" or "Invalid".
"""
def check_email(email:str):
    if email.count("@") == 1 and "." in email:
        return "valid"
    return "Invalid"
email="pujakumari11832@gmail.com"
email="kumukumar.ggdg@.hhgmail.com"
ans=check_email(email)
print(ans)