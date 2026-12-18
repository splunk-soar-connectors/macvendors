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

from soar_sdk.app import App
from soar_sdk.exceptions import ActionFailure

from .actions.lookup_mac import LookupMacOutput, LookupMacSummary, lookup_mac
from .client import get_vendor


app = App(
    name="MAC Vendors",
    app_type="information",
    logo="logo_macvendors.svg",
    logo_dark="logo_macvendors_dark.svg",
    product_vendor="MAC Vendors",
    product_name="MAC Vendors",
    publisher="Splunk",
    appid="4df6f326-2c0b-455a-b7ec-947ede4f92b8",
    fips_compliant=True,
)


@app.test_connectivity()
def test_connectivity() -> None:
    """Validate the asset configuration for connectivity."""
    if get_vendor("00:0C:29:BB:47:4D") is None:
        raise ActionFailure("The connectivity test address returned no vendor.")


app.register_action(
    lookup_mac,
    description="Query the Mac Vendor based on the OUI",
    action_type="investigate",
    read_only=True,
    render_as="table",
    output_class=LookupMacOutput,
    summary_type=LookupMacSummary,
)


if __name__ == "__main__":
    app.cli()
