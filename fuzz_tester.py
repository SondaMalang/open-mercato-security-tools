import requests
import logging
import random
import string

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class FuzzTester:
    def __init__(self, base_url="http://localhost:3000/api"):
        self.base_url = base_url

    def run_fuzz_test(self, endpoint):
        url = f"{self.base_url}/{endpoint}"
        payload = {"name": "A"*5000, "email": "!@#" * 50}
        logging.info(f"Running fuzz test against: {url}")
        try:
            response = requests.post(url, json=payload, timeout=5)
            if response.status_code in [400, 422]:
                logging.info("PASS: Server gracefully rejected malformed payload.")
            elif response.status_code >= 500:
                logging.critical("FAIL: Server crashed! Vulnerability detected.")
        except requests.exceptions.ConnectionError:
            logging.error("Connection refused. Test primed for execution.")

if __name__ == "__main__":
    fuzzer = FuzzTester()
    fuzzer.run_fuzz_test("crm/customers")