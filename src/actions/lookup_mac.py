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

from soar_sdk.abstract import SOARClient
from soar_sdk.action_results import ActionOutput, OutputField
from soar_sdk.params import Param, Params

from ..client import get_vendor


class LookupMacParams(Params):
    mac: str = Param(description="MAC address to lookup", primary=True, cef_types=["mac address"], column_name="MAC")


class LookupMacOutput(ActionOutput):
    vendor: str = OutputField(column_name="Vendor", example_values=["Apple, Inc."])


class LookupMacSummary(ActionOutput):
    vendor_found: bool


def lookup_mac(params: LookupMacParams, soar: SOARClient[LookupMacSummary]) -> list[LookupMacOutput]:
    vendor = get_vendor(params.mac)

    vendor_found = vendor is not None
    soar.set_summary(LookupMacSummary(vendor_found=vendor_found))
    soar.set_message(f"Vendor found: {vendor_found}")
    return [LookupMacOutput(vendor=vendor)] if vendor is not None else []
