# Security policy

## Reporting a vulnerability

Report vulnerabilities in this role privately, through [GitHub's private vulnerability reporting](https://github.com/libre-devops/ansible-role-qemu-host/security/advisories/new). Do not open a public issue.

## What the role does to a system

| Step | Effect |
|---|---|
| Packages | Installs from the machine's own repositories. |
| KVM | Accounts in the `kvm` group can start virtual machines. |

The role opens no ports and stores no secrets.
