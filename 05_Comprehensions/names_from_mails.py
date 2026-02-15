emails = ["alice@gmail.com", "bob.smith@yahoo.com", "carol@outlook.com"]

names = [ mail[: mail.index("@")] for mail in emails if '@' in mail]

print(names)

