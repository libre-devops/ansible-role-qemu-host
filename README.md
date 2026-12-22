<div align="center">
  <a href="https://libredevops.org">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://libredevops.org/assets/libre-devops-white.png">
      <img alt="Libre DevOps" src="https://libredevops.org/assets/libre-devops-black.png" width="300">
    </picture>
  </a>
</div>

# Ansible Role: QEMU host

Prepares a machine to build and test VM images with QEMU: QEMU itself, UEFI firmware, image tools and access to KVM. It works the same on a workstation and a CI runner.

[![CI](https://github.com/libre-devops/ansible-role-qemu-host/actions/workflows/ci.yml/badge.svg)](https://github.com/libre-devops/ansible-role-qemu-host/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/libre-devops/ansible-role-qemu-host?sort=semver&label=release)](https://github.com/libre-devops/ansible-role-qemu-host/releases/latest)
[![Galaxy](https://img.shields.io/badge/galaxy-libre__devops.qemu__host-EE0000?logo=ansible&logoColor=white)](https://galaxy.ansible.com/ui/standalone/roles/libre_devops/qemu_host/documentation/)
[![Licence](https://img.shields.io/github/license/libre-devops/ansible-role-qemu-host)](./LICENSE)

---

## What it does

| Step | What it does |
|---|---|
| Packages | Installs QEMU, UEFI firmware, `qemu-img`, `xorriso`, the SSH client and `pigz` from the distribution's own repositories. |
| Command | On Red Hat's family, links QEMU as `qemu-system-x86_64`, where Packer looks for it. |
| KVM | Adds the accounts you name to the `kvm` group, and says so when the machine has no KVM. |
| Result | Reports the paths a build needs, which differ by distribution, in `qemu_host_result`. |

## Contents

- [Requirements](#requirements)
- [Supported platforms](#supported-platforms)
- [Installation](#installation)
- [Quick start](#quick-start)
- [Role variables](#role-variables)
- [The result](#the-result)
- [Testing](#testing)
- [Developing](#developing)
- [Releasing](#releasing)

## Requirements

| What | Detail |
|---|---|
| Control node | `ansible-core` 2.16 or later. No collections. |
| The machine | x86-64, with `become: true`. KVM for builds at full speed. |

## Supported platforms

| Platform | Tested |
|---|---|
| RHEL 9 and compatible distributions | Molecule on AlmaLinux 9 |
| Debian 12 | Molecule |
| Ubuntu 24.04 | Molecule |

## Installation

```bash
ansible-galaxy role install libre_devops.qemu_host
```

To install from GitHub pinned to a release tag, use [`examples/requirements.yml`](./examples/requirements.yml). To use the role without Galaxy, see [`docs/using-without-galaxy.md`](./docs/using-without-galaxy.md).

## Quick start

```yaml
- name: Prepare this machine to build images
  hosts: localhost
  connection: local
  become: true
  roles:
    - role: libre_devops.qemu_host
      vars:
        qemu_host_kvm_users: [builder]
```

An account added to the `kvm` group must sign in again before it can use KVM.

## Role variables

| Variable | Default | Purpose |
|---|---|---|
| `qemu_host_packages` | `[]` | What to install. Empty means the role's own list for the distribution. |
| `qemu_host_extra_packages` | `[]` | Packages to install as well. |
| `qemu_host_kvm_users` | `[]` | Accounts that may use KVM. Each must exist already. |
| `qemu_host_require_kvm` | `false` | Stop with an error when the machine has no `/dev/kvm`. false only says QEMU will be slow. |
| `qemu_host_link_binary` | `true` | On Red Hat's family, link QEMU as `/usr/local/bin/qemu-system-x86_64`, where Packer looks for it. |

## The result

`qemu_host_result` holds:

| Key | Value |
|---|---|
| `binary` | QEMU's path. |
| `version` | Its version. |
| `kvm` | Whether the machine has `/dev/kvm`. |
| `firmware_code`, `firmware_vars` | The UEFI firmware's two files, for Packer's `efi_firmware_code` and `efi_firmware_vars`. |

## Testing

Molecule runs the role in containers and [Testinfra](https://testinfra.readthedocs.io/) checks that every command is there, that each path in `qemu_host_result` exists, and that QEMU starts with the firmware the role found. A second run changes nothing.

## Developing

You need [uv](https://docs.astral.sh/uv/), [just](https://github.com/casey/just) and [podman](https://podman.io/). CI runs the same recipes.

| Recipe | What it does |
|---|---|
| `just deps` | Installs the pinned Python tools (`uv.lock`) and the collections into `.ansible/`. |
| `just lint` | `yamllint`, `ansible-lint` on the production profile, `ruff` and `zizmor`. |
| `just test default [platform]` | The Molecule scenario. `just test default rhel9`. |
| `just converge default <platform>` | Runs it and leaves the container. `just login` opens a shell in it. |

## Releasing

1. Move the Unreleased entries in [`CHANGELOG.md`](./CHANGELOG.md) under the new version.
2. Run `just release 1.2.3`. It tags the commit and pushes the tag.
3. The Release workflow creates the GitHub release, imports the tag into Galaxy and installs it back from Galaxy to check. It needs the `GALAXY_API_KEY` secret from the libre-devops organisation.

## Licence

[MIT](./LICENSE).
