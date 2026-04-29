import requests
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class TenantIsolationTester:
    def __init__(self, base_url="http://localhost:3000/api"):
        self.base_url = base_url
        self.tenant_a_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.fake"
        self.tenant_b_id = "tenant-B-uuid-1234"

    def test_cross_tenant_access(self, endpoint):
        url = f"{self.base_url}/{endpoint}?tenant_id={self.tenant_b_id}"
        headers = {"Authorization": f"Bearer {self.tenant_a_token}"}
        logging.info(f"Testing cross-tenant access on: {url}")
        try:
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code in [403, 404]:
                logging.info(f"PASS: System correctly blocked Tenant A from accessing Tenant B data.")
            else:
                logging.warning(f"FAIL: Possible data leak. Status {response.status_code}.")
        except requests.exceptions.ConnectionError:
            logging.error("Connection refused. Platform offline, test primed for execution.")

if __name__ == "__main__":
    tester = TenantIsolationTester()
    tester.test_cross_tenant_access("crm/customers")