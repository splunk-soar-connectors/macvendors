# Copyright (c) 2026 Splunk Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from soar_sdk.app import App

from .lookup_mac import LookupMacOutput, LookupMacSummary, lookup_mac


def register_actions(app: App) -> None:
    app.register_action(
        lookup_mac,
        description="Query the Mac Vendor based on the OUI",
        action_type="investigate",
        read_only=True,
        render_as="table",
        output_class=LookupMacOutput,
        summary_type=LookupMacSummary,
    )
