**Unreleased**

* Converted the app to use the Splunk SOAR SDK.
* Requires Splunk SOAR 7.0.0 or later. Supports Python 3.13 and 3.15. Python 3.9 support was removed.
* Test connectivity now requires a vendor match and reports `Test connectivity successful` on success.
* Empty or unexpected vendor responses now fail. HTTP error messages report the status code and omit the vendor response body.
* Failed lookups omit the `mac` input and `vendor_found` summary from the action result.
