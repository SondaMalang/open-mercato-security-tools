import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class MercatoSecurityTester:
    def __init__(self, base_url="http://localhost:3000/api"):
        self.base_url = base_url

    def test_unauthorized_access(self, endpoint):
        url = f"{self.base_url}/{endpoint}"
        logging.info(f"Testing unauthorized access on: {url}")
        try:
            response = requests.get(url, timeout=5)
            if response.status_code in [401, 403]:
                logging.info(f"PASS: Endpoint {endpoint} correctly rejected unauthorized access (Status: {response.status_code}).")
            else:
                logging.warning(f"FAIL: Endpoint {endpoint} returned status {response.status_code}.")
        except requests.exceptions.ConnectionError:
            logging.error(f"Connection refused. Server offline, but test structure is ready.")

if __name__ == "__main__":
    tester = MercatoSecurityTester()
    for ep in ["crm/customers", "crm/deals", "orders/shipments"]:
        tester.test_unauthorized_access(ep)