import tkinter as tk
from tkinter import scrolledtext, messagebox
from modules.port_scanner import scan_ports
from modules.banner import grab_banner
from modules.valnerabilities import check_vulnerabilities
import threading


def start_scan():
    target = entry_target.get()

    if not target:
        messagebox.showerror("Error", "Please enter target IP")
        return

    output_area.delete(1.0, tk.END)
    output_area.insert(tk.END, f"[+] Scanning {target}...\n\n")

    def run_scan():
        open_ports = scan_ports(target)

        results = []

        for port in open_ports:
            banner = grab_banner(target, port)
            vulns = check_vulnerabilities(port, banner)

            result_text = f"Port: {port}\nBanner: {banner}\n"

            if vulns:
                result_text += "Vulnerabilities:\n"
                for v in vulns:
                    result_text += f" - {v}\n"
            else:
                result_text += "Vulnerabilities: None\n"

            result_text += "-"*40 + "\n"

            output_area.insert(tk.END, result_text)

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

                if r["vulnerabilities"]:
                    for v in r["vulnerabilities"]:
                        f.write(f" - {v}\n")
                else:
                    f.write(" - None\n")

        output_area.insert(tk.END, "\n[✔] Scan Complete. Report saved.\n")

    threading.Thread(target=run_scan).start()


# UI Setup
app = tk.Tk()
app.title("Network Security Scanner")
app.geometry("700x500")
app.configure(bg="black")

# Title
title = tk.Label(app, text="Network Scanner", fg="lime", bg="black", font=("Consolas", 18))
title.pack(pady=10)

# Input
frame = tk.Frame(app, bg="black")
frame.pack()

label = tk.Label(frame, text="Target IP:", fg="white", bg="black")
label.pack(side=tk.LEFT)

entry_target = tk.Entry(frame, width=30)
entry_target.pack(side=tk.LEFT, padx=5)

scan_btn = tk.Button(app, text="Start Scan", command=start_scan, bg="green", fg="white")
scan_btn.pack(pady=10)

# Output
output_area = scrolledtext.ScrolledText(app, width=80, height=20, bg="black", fg="lime")
output_area.pack(pady=10)

app.mainloop()