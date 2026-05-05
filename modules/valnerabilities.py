def check_vulnerabilities(port, banner):
    vulnerabilities = []

    banner = banner.lower()

    # FTP Check
    if port == 21:
        vulnerabilities.append("FTP detected - ممكن anonymous login")

    # SSH Check
    if "ssh" in banner:
        vulnerabilities.append("SSH detected - Check for weak credentials")

    # HTTP Check
    if "http" in banner:
        vulnerabilities.append("HTTP service - Check for security headers")

    # Old Apache Example
    if "apache" in banner:
        vulnerabilities.append("Apache detected - Check version for CVEs")

    return vulnerabilities