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

import httpx2
import pytest

from src.actions.lookup_mac import LookupMacParams
from src.app import app


@pytest.fixture
def results(monkeypatch):
    results = []
    monkeypatch.setattr(app.actions_manager, "add_result", results.append)
    return results


@pytest.mark.parametrize(
    ("status_code", "body", "expected_status", "expected_vendor"),
    [
        (200, "VMware, Inc.", True, "VMware, Inc."),
        (200, "Vendor Not Found", True, None),
        (200, "", False, None),
        (404, "Not Found", False, None),
        (429, "Too Many Requests", False, None),
    ],
)
def test_lookup_preserves_playbook_results(monkeypatch, results, status_code, body, expected_status, expected_vendor):
    mac = "00:0C:29:BB:47:4D"

    def get(url, *, timeout):
        assert url == f"https://api.macvendors.com/{mac}"
        assert timeout == 30
        return httpx2.Response(status_code, text=body)

    monkeypatch.setattr(httpx2, "get", get)
    action = app.actions_manager.get_action("lookup_mac")

    assert action(LookupMacParams(mac=mac)) is expected_status
    (result,) = results
    assert result.get_data() == ([{"vendor": expected_vendor}] if expected_vendor is not None else [])
    if expected_status:
        assert result.get_param() == {"mac": mac}
        assert result.get_summary() == {"vendor_found": expected_vendor is not None}
        assert result.get_message() == f"Vendor found: {expected_vendor is not None}"
    else:
        assert result.get_summary() == {}
        assert result.get_message().startswith("Action failure in lookup mac: MAC Vendors returned ")


def test_lookup_accepts_mixed_mac_separators(monkeypatch, results):
    mac = "00:0C-29:BB-47:4D"

    def get(url, *, timeout):
        assert url == f"https://api.macvendors.com/{mac}"
        return httpx2.Response(200, text="VMware, Inc.")

    monkeypatch.setattr(httpx2, "get", get)
    action = app.actions_manager.get_action("lookup_mac")

    assert action(LookupMacParams(mac=mac)) is True
    (result,) = results
    assert result.get_param() == {"mac": mac}
    assert result.get_data() == [{"vendor": "VMware, Inc."}]
    assert result.get_summary() == {"vendor_found": True}


@pytest.mark.parametrize("mac", ["00:0C:::__29:BB:47:4D", "00000:0C:29:BB:47:4D", "00:@#$%##%0C:29:BB:47:4D"])
def test_lookup_rejects_malformed_mac(monkeypatch, results, mac):
    def get(*args, **kwargs):
        pytest.fail("Malformed input reached the vendor API.")

    monkeypatch.setattr(httpx2, "get", get)
    action = app.actions_manager.get_action("lookup_mac")

    assert action(LookupMacParams(mac=mac)) is False
    (result,) = results
    assert result.get_summary() == {}
    assert result.get_message() == "Action failure in lookup mac: Invalid MAC address or prefix."


@pytest.mark.parametrize("body, expected", [("VMware, Inc.", True), ("Vendor Not Found", False)])
def test_connectivity_checks_known_address(monkeypatch, results, body, expected):
    def get(url, *, timeout):
        assert url == "https://api.macvendors.com/00:0C:29:BB:47:4D"
        return httpx2.Response(200, text=body)

    monkeypatch.setattr(httpx2, "get", get)
    action = app.actions_manager.get_action("test_connectivity")

    assert action() is expected
    (result,) = results
    assert result.get_status() is expected
