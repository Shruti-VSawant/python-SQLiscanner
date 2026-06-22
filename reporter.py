def generate_report(results):

    with open("report.txt", "w") as file:

        file.write("SQL Injection Scanner Report\n")
        file.write("=" * 50 + "\n\n")

        if not results:
            file.write("No vulnerabilities detected.\n")
            return

        for result in results:
            file.write(f"Target URL : {result['url']}\n")
            file.write(f"Payload    : {result['payload']}\n")
            file.write(f"Status     : {result['status']}\n")
            file.write("-" * 50 + "\n")