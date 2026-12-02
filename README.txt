Cloyuri OS — Android 17 source manifest

Cloyuri is based on CodeLinaro/CLO Android sources, with AOSP, LineageOS and
other upstream components. Each repository retains its own copyright and
license notices. This manifest is a source-publication snapshot, not a claim
that the ROM or every feature has passed release validation.

Source layout
  vendor/cloyuri                 shared branding, configuration and build tools
  frameworks/*, packages/*       framework, system UI, apps and system modules
  device/xiaomi/fuxi             Xiaomi 13 device configuration
  device/honor/HNAAP             HONOR WIN device configuration (honor group)
  device/xiaomi/*-common         shared platform configuration
  vendor/*                      vendor integration and optional dependencies

Device repositories are separate from framework and shared-brand repositories.
Some legacy prototype code remains in the device source and is not a statement
that every component has completed architectural cleanup.

Download source into an empty directory with the Android repo tool:
  repo init -u https://github.com/zhizhuzhizhuzhi/cloyuri_manifest -b cloyuri-17.0
  repo sync -c -j8

The manifest pins exact published commits. Untouched platform projects remain
on their CodeLinaro upstream remotes. projects.json lists the Cloyuri-owned
repositories and their revisions. Most newly published repositories are
current-tree snapshots; full upstream ancestry is not included. Consult each
CLOYURI_PUBLICATION.json for its original source revision.

External prerequisites
Google proprietary APKs, vendor proprietary prebuilts and the prebuilt device
kernel are not distributed by this source publication. external-prebuilts.json
lists omitted files and their expected Git blob hashes. Obtain the required
files from an authorized source and restore them at the recorded source paths.
Existing device extraction scripts and proprietary-files lists are preserved
where available. Their applicability to a particular firmware is not newly
validated by this publication. No automatic downloader for omitted files is
provided. A plain repo sync alone is therefore not a complete fuxi build setup.

Build after satisfying the external dependencies:
  ./build-cloyuri.sh --lunch cloyuri_fuxi-cp2a-userdebug --jobs 32

The optional GApps product is cloyuri_fuxi_gapps-cp2a-userdebug and additionally
requires its Google prebuilts. These are examples for the included fuxi product;
other devices require their own device trees and supported lunch targets.
The build tool accepts explicit output paths, jobs and targets; run --help.
Signing keys, user keyboxes and account credentials are not included. Use your
own external signing configuration. Do not use public Android test keys for a
production release.

Validation limits
Source inventories, publication scans, Git refs and manifest structure are
checked. A full clean checkout/build and release-signing validation of this
public snapshot have NOT been completed. This publication supplies source; it
is not a ready-to-flash release or a guarantee that all features work.

Licensing
The manifest and Cloyuri-authored publication documentation use Apache-2.0.
This does not relicense the projects referenced by the manifest. Keep all
upstream notices. Font and brand-asset notices remain in their own repository.


HONOR WIN
Include the honor group when initializing the same manifest:
  repo init -u https://github.com/zhizhuzhizhuzhi/cloyuri_manifest -b cloyuri-17.0 -g default,honor
The product is cloyuri_HNAAP-cp2a-userdebug. Its matched OEM images and
proprietary libraries are external inputs. This public snapshot was not used
to validate a clean HONOR WIN build.
