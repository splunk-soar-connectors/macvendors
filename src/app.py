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

from .actions import register_actions
from .asset import Asset
from .test_connectivity import run_test_connectivity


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
    asset_cls=Asset,
)


app.test_connectivity()(run_test_connectivity)
register_actions(app)


if __name__ == "__main__":
    app.cli()
