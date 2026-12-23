# Changelog

Notable changes to this role. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## Unreleased

## 1.0.1 - 2026-12-23

### Fixed

- On Debian and Ubuntu, the role refreshes the package lists before it installs anything. With old lists, as on a GitHub-hosted runner, it asked for package versions the mirrors no longer had.

## 1.0.0 - 2026-12-22

### Added

- The role. It installs QEMU, UEFI firmware and image tools, lets accounts use KVM, and reports the paths a build needs.
