import csv
import os
import requests


URL = f"https://{os.environ['NATION_SLUG']}.nationbuilder.com/api/v1/donations/"


def delete_nationbuilder_donations(filename, offset=0, limit=-1):
    with open(filename, newline="") as f:
        for count, _donation_id in enumerate(csv.reader(f), 1):
            if count >= offset:
                donation_id = _donation_id[0]

                if donation_id != "nationbuilder_id":
                    delResp = requests.delete(
                        URL + donation_id,
                        params={
                            "access_token": os.environ["API_KEY"]
                        },
                    )

                    print(delResp.status_code)

                    print(f"{count}: {donation_id}")

                    if count == limit:
                        break
