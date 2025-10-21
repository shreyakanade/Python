email = input("Enter Your Email: ").strip().lower()
username, _, domain_name = email.partition("@")
print(f"\nYour username is: '{username}', and your domain is: '{domain_name}'")
