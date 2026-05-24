import requests
from datetime import datetime
import csv
import os

LOGFILE = "ip_history.csv"
COUNTFILE = "lookup_count.txt"


def increment_counter():

    count = 0

    if os.path.exists(COUNTFILE):

        with open(COUNTFILE, "r") as f:
            count = int(f.read())

    count += 1

    with open(COUNTFILE, "w") as f:
        f.write(str(count))

    return count


ip = input(
    "Enter IP address: "
)


try:

    response = requests.get(
        f"http://ip-api.com/json/{ip}",
        timeout=5
    )

    data = response.json()


    count = increment_counter()


    print("\n===== RESULTS =====\n")

    print(
        "IP:",
        data.get("query")
    )

    print(
        "Country:",
        data.get("country")
    )

    print(
        "Region:",
        data.get("regionName")
    )

    print(
        "ISP:",
        data.get("isp")
    )

    print(
        "Organization:",
        data.get("org")
    )


    private_ranges = (
        "192.168",
        "10.",
        "172."
    )


    if ip.startswith(
            private_ranges
    ):

        print(
            "\nSTATUS:",
            "\033[93mPrivate/Internal IP\033[0m"
        )

    else:

        print(
            "\nSTATUS:",
            "\033[92mPublic IP\033[0m"
        )


    suspicious_regions = [
        "Unknown",
        None
    ]


    if data.get(
            "regionName"
    ) in suspicious_regions:

        print(
            "\033[91mWARNING:"
            " Unknown region\033[0m"
        )


    file_exists = os.path.exists(
        LOGFILE
    )


    with open(
        LOGFILE,
        "a",
        newline=""
    ) as file:

        writer = csv.writer(
            file
        )

        if not file_exists:

            writer.writerow(
                [
                    "Timestamp",
                    "IP",
                    "Country",
                    "ISP"
                ]
            )

        writer.writerow(
            [
                datetime.now(),
                ip,
                data.get("country"),
                data.get("isp")
            ]
        )


    print(
        "\nLookup saved:"
        " ip_history.csv"
    )

    print(
        "Total lookups:",
        count
    )


except Exception:

    print(
        "\nLookup failed."
    )
