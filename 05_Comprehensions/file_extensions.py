files = ["report.pdf", "archive.tar.gz", "README", "photo.jpg", ".gitignore"]

extensions = [ fileName.rsplit(".", 1)[1] for fileName in files if '.' in fileName and not fileName.startswith(".")]

print(extensions)