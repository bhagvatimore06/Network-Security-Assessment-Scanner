
import nmap

def scan_network(target):
    scanner = nmap.PortScanner()

    print("Starting Scan...")

    scanner.scan(
        target,
        arguments="-sV --version-intensity 7 --script vulners -p 1-1024"
    )

    results = []

    for host in scanner.all_hosts():
        for protocol in scanner[host].all_protocols():
            for port, details in scanner[host][protocol].items():

                version = details.get("version", "").strip()
                product = details.get("product", "").strip()

                if product and version:
                    software_version = f"{product} {version}"
                else:
                    software_version = product or version or "Unknown"

                script_data = details.get("script", {})
                cve_data = script_data.get("vulners", "")

                if not cve_data:
                    cve_data = "No CVE matched by Nmap"

                results.append({
                    "port": port,
                    "state": details.get("state", "unknown"),
                    "service": details.get("name", "unknown"),
                    "version": software_version,
                    "cve": str(cve_data)
                })

    return results
