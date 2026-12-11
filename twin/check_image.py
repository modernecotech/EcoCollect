"""Read the dashboard over HTTP inside the built container and verify its campaign."""
import json
from http.server import ThreadingHTTPServer
from threading import Thread
from urllib.request import urlopen

from service.public_evidence import EvidenceHandler


with ThreadingHTTPServer(("127.0.0.1", 0), EvidenceHandler) as http:
    worker = Thread(target=http.handle_request)
    worker.start()
    with urlopen(f"http://127.0.0.1:{http.server_port}/baghdad/twin", timeout=15) as response:
        assert response.headers.get_content_type() == "text/html"
        page = response.read().decode()
    worker.join()
data = json.loads(page.split('<script type="application/json" id="data">', 1)[1].split("</script>", 1)[0])
assert len(data["scenarios"]) == 18 and len(data["orders"]) == 18 * 365
assert all(s["data_class"] == "simulated" for s in data["scenarios"])
