Cloyuri OS — Android 17
========================

Cloyuri uses CodeLinaro, Android Open Source Project and LineageOS sources.
The manifest pins platform and product revisions. Keep each component's
copyright notices and license terms.

Source layout
-------------

  frameworks/*, packages/*   Shared platform code, SystemUI, apps and modules
  vendor/cloyuri             Common branding, configuration and build tools
  device/cloyuri             Shared platform configuration
  device/xiaomi              Xiaomi products and platform-specific HALs
  device/honor/HNAAP         HONOR WIN configuration and partition contract
  vendor/*                   Vendor integration and external input definitions

Settings owns the hotspot preferences. The Wi-Fi module implements the
tethering policy. Product overlays declare hardware capabilities. Keep
panel curves, touch sampling and memory thresholds with the product that
has been tested with those values.

Checkout
--------

Start in an empty directory with the Android repo tool. This example selects
all three devices. For Xiaomi 13 alone omit -g. For Xiaomi 17 select
default,pudding. For HONOR WIN select default,honor.

  repo init -u https://github.com/zhizhuzhizhuzhi/cloyuri_manifest -b cloyuri-17.0 -g default,pudding,honor
  repo sync -c -j8

Both SM8850 products inherit device/cloyuri/sm8850-common. Project groups
control what is checked out. Product makefiles select providers at build time.
Build directly from the pinned sources without applying a patch series.

External prerequisites
----------------------

Supply matching firmware, vendor binaries, device kernels, optional Google
packages and other external inputs from authorized sources. The inventory
in external-prebuilts.json records paths relative to each project. New
entries use SHA-256. Earlier entries use Git blob object IDs. Keep private
keys and credentials outside the source checkout.

The public tree does not contain every input needed for a clean build.
For the RemoteKeyProvisioning development fixtures use the matching CLO
platform/packages/modules/RemoteKeyProvisioning source at
44514f6d159f56e9a726efb965b67d8a92dc4492 and verify the listed digests.
For fuxi restore the indicated Qualcomm init input as well as the SM8550
vendor and kernel set. For pudding see device/xiaomi/pudding/BUILDING.md.
For HNAAP supply the matching OEM boot chain, HALs, display runtime and
partition images described in device/honor/HNAAP/README.md.

From the Android root use Python 3.11 or newer to check the manifest and
inventory. The checkout option verifies SHA-256 entries in present project
directories. Optional inputs may be unnecessary for a particular product.
The pudding check also verifies the external kernel directory.

  python3 .repo/manifests/verify.py
  python3 .repo/manifests/verify.py --checkout .
  python3 device/xiaomi/pudding/tools/verify-dependencies.py

Build
-----

Select one target per invocation. The build script isolates output by lunch
target by default. Use --out to override the output directory.

  bash build-cloyuri.sh --lunch cloyuri_fuxi_gapps-cp2a-userdebug -- fastbootpackage
  bash build-cloyuri.sh --lunch cloyuri_pudding_gapps-cp2a-userdebug -- fastbootpackage
  bash build-cloyuri.sh --lunch cloyuri_HNAAP-cp2a-userdebug -- fastbootpackage

The Xiaomi products also support the corresponding base target without
the _gapps suffix. Use an external signing configuration for production.
Test keys are for development only.

Validation and provenance
-------------------------

Run these checks in a checkout that contains the relevant device groups.

  python3 vendor/cloyuri/build/tools/test_fastboot_package.py
  python3 device/honor/HNAAP/tools/test_package_fastboot.py
  python3 device/xiaomi/sm8550-common/tests/test_device_hooks.py

The manifest lists exact commits in projects.json. Many imported projects
start with source snapshots. Historical CLOYURI_PUBLICATION.json files
describe the initial import. Follow Git history for subsequent changes.
A package check alone cannot establish runtime hardware compatibility.
A clean build using only a fresh public checkout has not been verified.

The manifest and Cloyuri-authored documentation are licensed under
Apache-2.0. Third-party code, fonts, assets and firmware retain their
respective license terms.
