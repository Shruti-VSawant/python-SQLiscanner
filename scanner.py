import requests
import time
from concurrent.futures import ThreadPoolExecutor

from logger import log_message
from reporter import generate_report


SQL_ERRORS = [
    "sql syntax",
    "mysql",
    "sqlite",
    "postgresql",
    "oracle",
    "syntax error",
    "odbc"
]

RESULTS = []


def load_payloads():

    with open("payloads.txt", "r") as file:
        return [line.strip() for line in file]


def test_payload(url, parameter, payload):

    params = {
        parameter: payload
    }

    try:

        response = requests.get(
            url,
            params=params,
            timeout=5
        )

        page = response.text.lower()

        for error in SQL_ERRORS:

            if error in page:

                message = (
                    f"[VULNERABLE] "
                    f"{url} | Payload: {payload}"
                )

                print(message)
                log_message(message)

                RESULTS.append(
                    {
                        "url": url,
                        "payload": payload,
                        "status": "Possible SQL Injection"
                    }
                )

                return

        print(f"[SAFE] Payload tested: {payload}")

    except Exception as e:

        error_message = (
            f"[ERROR] {url} | {e}"
        )

        print(error_message)
        log_message(error_message)

    time.sleep(1)


def scan(url, parameter):

    payloads = load_payloads()

    with ThreadPoolExecutor(max_workers=5) as executor:

        for payload in payloads:

            executor.submit(
                test_payload,
                url,
                parameter,
                payload
            )


def main():

    print("\nSQL Injection Scanner\n")

    url = input("Target URL: ")
    parameter = input("Parameter Name: ")

    scan(url, parameter)

    generate_report(RESULTS)

    print("\nScan Completed")
    print("Report saved as report.txt")


if __name__ == "__main__":
    main()