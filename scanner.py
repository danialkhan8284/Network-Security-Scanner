import argparse
from modules.port_scanner import scan_ports
from modules.banner import grab_banner
from modules.valnerabilities import check_vulnerabilities

def main():
    parser = argparse.ArgumentParser(description="Network Security Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP")
    args = parser.parse_args()

    target = args.target
    print(f"\n[+] Scanning Target: {target}\n")

    open_ports = scan_ports(target)

    results = []

    for port in open_ports:
        banner = grab_banner(target, port)
        vulns = check_vulnerabilities(port, banner)

        results.append({
            "port": port,
            "banner": banner,
            "vulnerabilities": vulns
        })

    # Save report
    with open("reports/report.txt", "w") as f:
        f.write(f"Scan Report for {target}\n")
        f.write("="*40 + "\n")

        for r in results:
            f.write(f"\nPort: {r['port']}\n")
            f.write(f"Banner: {r['banner']}\n")
            f.write("Vulnerabilities:\n")

            if r["vulnerabilities"]:
                for v in r["vulnerabilities"]:
                    f.write(f" - {v}\n")
            else:
                f.write(" - None\n")

    print("\n[✔] Scan Complete. Report saved in reports/report.txt\n")


if __name__ == "__main__":
    main()