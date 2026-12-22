"""What the role installs, and that what it reports is there and works."""

import json
import os

import pytest
from testinfra.utils.ansible_runner import AnsibleRunner

# Straight to each container: through Ansible, every command would start an Ansible of its own.
testinfra_hosts = [f"podman://{name}" for name in AnsibleRunner(os.environ["MOLECULE_INVENTORY_FILE"]).get_hosts("all")]


@pytest.fixture
def result(host):
    return json.loads(host.file("/var/tmp/qemu-host-result.json").content_string)


@pytest.mark.parametrize("command", ["qemu-system-x86_64", "qemu-img", "xorriso", "ssh-keygen", "pigz", "tree"])
def test_a_command_is_installed(host, command):
    assert host.exists(command)


def test_the_account_may_use_kvm(host):
    assert "kvm" in host.user("builder").groups


def test_the_reported_paths_exist(host, result):
    assert host.file(result["binary"]).exists
    assert host.file(result["firmware_code"]).size > 1024**2
    assert host.file(result["firmware_vars"]).exists
    assert result["kvm"] == host.file("/dev/kvm").exists


def test_the_reported_version(host, result):
    assert f"version {result['version']}" in host.check_output("qemu-system-x86_64 --version")


def test_qemu_starts_with_the_firmware(host, result):
    """Emulated, since a container may have no KVM: the machine is made and stops at once."""
    command = (
        "echo quit | timeout 60 qemu-system-x86_64 -machine q35,accel=tcg -m 256 -display none -monitor stdio "
        f"-drive if=pflash,format=raw,readonly=on,file={result['firmware_code']} -S"
    )
    assert host.run(command).rc == 0
