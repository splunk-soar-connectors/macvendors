# Copyright (c) 2018-2026 Splunk Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under
# the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
# either express or implied. See the License for the specific language governing permissions
# and limitations under the License.

import re
from urllib.parse import quote

from soar_sdk.exceptions import ActionFailure


_API_URL = "https://api.macvendors.com"
_MAC_ADDRESS = re.compile(
    r"[0-9a-f]{6,16}"
    r"|(?:[0-9a-f]{2}:){2,7}[0-9a-f]{1,2}"
    r"|(?:[0-9a-f]{2}-){2,7}[0-9a-f]{1,2}"
    r"|(?:[0-9a-f]{4}\.){1,3}[0-9a-f]{2,4}",
    re.IGNORECASE,
)


def get_vendor(mac: str) -> str | None:
    """Look up a MAC address through the anonymous plain-text endpoint."""
    import httpx2

    mac = mac.strip()
    if not _MAC_ADDRESS.fullmatch(mac):
        raise ActionFailure("Invalid MAC address or prefix.")

    try:
        response = httpx2.get(f"{_API_URL}/{quote(mac, safe=':')}", timeout=30)
    except httpx2.RequestError as exc:
        raise ActionFailure("Could not connect to MAC Vendors.") from exc

    if not response.is_success:
        raise ActionFailure(f"MAC Vendors returned HTTP {response.status_code}.")

    content_type = response.headers.get("Content-Type", "").partition(";")[0].strip().lower()
    if content_type != "text/plain" or not response.text.strip():
        raise ActionFailure("MAC Vendors returned an unexpected response. Expected a plain-text vendor name.")

    if "vendor not found" in response.text.lower():
        return None
    return response.text
