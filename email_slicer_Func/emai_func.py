# Function to slice the email into username and domain.
def slicer(email):
    if "@" in email and "." in email.split("@")[1]:
        username, domain, = email.split("@")
        return username, domain
    else:
        return None, None