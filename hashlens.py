import hashlib
import sys

import requests
from getpass4 import getpass


def main():
    password = getpass("Password: ")
    encoded_text = hashlib.sha1(password.encode("utf-8")).hexdigest()
    request_parameter = encoded_text[0:5]
    encoded_text = encoded_text[5:].upper()

    try:
        response = requests.get(
            f"https://api.pwnedpasswords.com/range/{request_parameter}"
        )
        response_text = response.text

        if password == "":
            print("Empty password")
            sys.exit()

        elif response.status_code == 200:
            # Pwned as in "owned" i.e if password has been breached
            check_pwned(response_text, encoded_text)

        elif response.status_code == 304:
            print("Not found, your password is safe!...for now")

    except requests.exceptions.HTTPError:
        print("Connection failed, try again")
        sys.exit()

    except requests.exceptions.RequestException:
        print("Unknown error, try again")
        sys.exit()


def check_pwned(response, encoded):
    response = response.splitlines()
    for x in response:
        formatted = x.split(":")
        if encoded in formatted:
            return print(
                "\nThis password is not safe and has been breached, immediate action is advised!"
            )
    print("Not found, your password is safe!...for now")


if __name__ == "__main__":
    main()
    