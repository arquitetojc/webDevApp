"""
Written by: Jose-Claudio
Date: 02 Dec 2026

CST8279 | Final Assignment

Exploring Python in Aveva
"""

import requests


class PIEmulatorClient:
    def __init__(self, base_url="http://127.0.0.1:5050/piwebapi", timeout=5):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def _get(self, path, params=None):
        resp = self.session.get(f"{self.base_url}{path}", params=params, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def get_root_elements(self, db_webid="db_nugreen"):
        return self._get(f"/databases/{db_webid}/elements").get("Items", [])

    def get_child_elements(self, element_webid):
        return self._get(f"/elements/{element_webid}/elements").get("Items", [])

    def get_attributes(self, element_webid):
        return self._get(f"/elements/{element_webid}/attributes").get("Items", [])

    def get_current_value(self, stream_webid):
        return self._get(f"/streams/{stream_webid}/value")

    def get_recorded(self, stream_webid, start_time="*-1h", end_time="*"):
        params = {"startTime": start_time, "endTime": end_time}
        return self._get(f"/streams/{stream_webid}/recorded", params=params).get("Items", [])

    def get_interpolated(self, stream_webid, start_time="*-1h", end_time="*", interval="1m"):
        params = {"startTime": start_time, "endTime": end_time, "interval": interval}
        return self._get(f"/streams/{stream_webid}/interpolated", params=params).get("Items", [])