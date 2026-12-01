# Joining my Ubuntu target to Active Directory

[Home](../../README.md) · [Lab 05 case study](README.md) · [Server/domain setup](../../docs/build-guide/12-active-directory.md) · [Ubuntu platform](../../platforms/ubuntu-target/README.md)

**Status:** completed in the lab results recorded by 27 November 2026; documentation checked 29 November 2026. **Systems:** Ubuntu target on VMware Fusion and DC01 on Proxmox.

## What I did and why

I wanted my Linux target to use the same directory identities as Windows 11. I used **realmd** to discover/join the AD domain and **SSSD** to resolve domain identities and authenticate users. This gave me a Windows/Linux identity baseline for later authentication-monitoring exercises.

I checked the join, the running service, user/group lookup and an actual password login separately. The login initially succeeded with a missing-home-directory warning. Enabling PAM automatic home creation fixed that final part. I also moved the computer account into my Servers OU from the DC.

| Check | Recorded result |
|---|---|
| Domain enrollment | Machine successfully enrolled using realmd/SSSD |
| SSSD | Active/running |
| Domain identity lookup | Ordinary AD user resolved; expected Domain Users and lab analyst memberships present |
| AD computer object | Present and placed in the Servers OU |
| Password authentication | Domain user successfully opened a Linux session |
| Home directory | Created after enabling PAM home creation; ownership checked |
| Wazuh monitoring on this target | Separate milestone; enrollment and fresh Linux telemetry not yet verified |

The commands below are reproduction instructions with locally entered values. They are not output copied from my systems. My private domain name, user principals, addresses, SIDs and identity screenshots are excluded.

## 1. Prepare the Ubuntu guest and private inputs

I first established lab connectivity and SSH access through my existing management path. Before a new join, keep console access available, use a unique guest hostname and make sure the lab DC/DNS is reachable. Maintain a local administrative account for recovery.

Run the Linux blocks in **Bash on the Ubuntu target**, using one local session. Enter ordinary configuration values when prompted; passwords are requested later by the authentication tools.

```bash
read -r -p 'Private lab DNS domain: ' LabDomain
read -r -p 'DC lab DNS address: ' DcDns
read -r -p 'Ubuntu lab network interface: ' LabInterface
read -r -p 'Account permitted to join computers: ' JoinUser
read -r -p 'Ordinary AD test user, short name: ' DomainUser

hostnamectl
ip -brief address
resolvectl status
timedatectl status
```

Use the Ubuntu guest's actual lab interface name. Interface names and DC addresses depend on the local environment. The guest clock must be correct and synchronised for Kerberos; fix a time problem before proceeding.

## 2. Configure and verify domain DNS

I used the DC's DNS service so the target could discover the lab directory. A resolver that only knows public names is insufficient for the private AD service records.

For a temporary per-interface discovery check on a system using systemd-resolved:

```bash
sudo resolvectl dns "$LabInterface" "$DcDns"
sudo resolvectl domain "$LabInterface" "~$LabDomain"
resolvectl query --type=SRV "_ldap._tcp.dc._msdcs.$LabDomain"
```

The SRV lookup should return the lab's domain-controller records. These resolver commands are temporary. Persist the intended DNS/search configuration in the guest's existing network configuration before relying on it after a reboot.

For a Netplan-managed guest, inspect `sudo netplan get` and the existing files in `/etc/netplan`. Merge the equivalent of this fragment into the **existing lab interface** definition, preserving its real address, DHCP and route settings. Replace every uppercase placeholder locally; this is not a complete replacement file.

```yaml
network:
  version: 2
  ethernets:
    LAB_INTERFACE:
      nameservers:
        addresses: [DC_DNS_IP]
        search: [LAB_DNS_DOMAIN]
```

If that interface receives DNS from DHCP, check whether it overrides the intended lab resolver; Netplan supports `dhcp4-overrides: {use-dns: false}` when appropriate. Review the merged configuration rather than leaving duplicate active `.yaml` backups. From a console-accessible session, validate with `sudo netplan generate` and `sudo netplan try`, confirm connectivity, then recheck `resolvectl status` and the SRV query. For a NetworkManager-managed desktop, set the equivalent DNS values in its active connection profile instead.

A temporary download/NAT adapter was used during setup. Verify the intended lab path still works after disconnecting it; its presence or removal does not prove complete network isolation. Persistent DNS after a reboot is a useful follow-up check, not a separately recorded result of this walkthrough.

## 3. Install the join components and discover AD

My setup used realmd, SSSD, NSS/PAM integration, adcli and the Samba helper packages. This reproduction also explicitly includes Ubuntu's documented AD provider package:

```bash
sudo apt update
sudo apt install realmd sssd sssd-ad sssd-tools libnss-sss libpam-sss \
  adcli samba-common-bin packagekit
realm discover --verbose "$LabDomain"
```

Discovery should identify an Active Directory server and SSSD client support. Stop to resolve DNS, connectivity or clock problems if it fails; repeatedly attempting enrollment does not fix a missing discovery path.

## 4. Join and check membership

On a target that has not already joined the domain:

```bash
sudo realm join --verbose --user="$JoinUser" "$LabDomain"
realm list
systemctl is-active sssd
id "$DomainUser@$LabDomain"
getent passwd "$DomainUser@$LabDomain"
```

Enter the join account's password only at the tool's password prompt. Use an account with the required join permission; the later login test uses an ordinary AD account.

Check that `realm list` reports configured membership with SSSD, the service is active, and identity lookup returns the expected user/groups. **An `id` result proves identity resolution; it does not prove that the user's password login succeeds.**

## 5. Verify the computer and OU on DC01

Run this block in **PowerShell on DC01**, or an authorised Windows administration host with the Active Directory module. It does not run in Ubuntu Bash.

```powershell
$ComputerName = Read-Host 'Ubuntu AD computer name'
Get-ADComputer -Identity $ComputerName |
    Select-Object Name,Enabled,DistinguishedName

$ServersOu = Read-Host 'Existing Servers OU distinguished name'
Get-ADComputer -Identity $ComputerName |
    Move-ADObject -TargetPath $ServersOu

Get-ADComputer -Identity $ComputerName |
    Select-Object Name,Enabled,DistinguishedName
```

Check the existing OU before moving the object; OU placement can affect policy scope. I verified the Ubuntu object in my Servers OU. The public commands prompt for the private directory path instead of embedding it.

## 6. Test password login and home creation

Back on Ubuntu, enable the home-creation component:

```bash
sudo pam-auth-update --enable mkhomedir
```

Then, from the **ordinary local user's shell**, authenticate as the AD test user:

```bash
su - "$DomainUser@$LabDomain"
```

Enter that domain user's password. Do not use a root shell to demonstrate password authentication, since root may switch users without supplying it. Inside the new domain-user session:

```bash
whoami
id
pwd
ls -ld .
stat -c '%U %G %a %n' .
```

Confirm the session belongs to the expected domain user, the correct groups are present, the shell starts in the user's home directory and ownership is appropriate. In my first attempt the password login worked but the directory was absent; after enabling `mkhomedir`, a fresh login created it and the checks passed. Use `exit` to return to the original local session.

This local `su` test does not establish that domain SSH login, sudo privileges or all Group Policy behaviour have also been validated. Those need their own checks and deliberate access policy.

## Troubleshooting I worked through

| Symptom | What it meant / what to check |
|---|---|
| Domain discovery fails | Check the DC DNS path, AD SRV records, guest time and intended lab connectivity before retrying the join |
| `Get-ADComputer: command not found` in Ubuntu | I was using the wrong execution host; run the AD command in Windows PowerShell with its module |
| `id` works but login is untested | Identity lookup and password authentication are different checkpoints |
| Login works but warns that the home directory is missing | I enabled PAM home creation, started a new session and verified directory ownership |
| AD login works but no Linux events appear in Wazuh | Domain membership does not install/enroll a Wazuh agent; verify that monitoring path separately |

## Where I am now

The Ubuntu domain join and login environment are validated in my recorded tests. Next I need to enroll this target in Wazuh, confirm manager-side Active status and generate fresh Linux authentication/security events to prove collection. I have not marked those monitoring results complete.

References: [Ubuntu Server — SSSD with Active Directory](https://ubuntu.com/server/docs/how-to/sssd/with-active-directory/) and [Netplan configuration](https://netplan.readthedocs.io/en/stable/netplan-yaml/). My lab results above are separate from the vendor's reproduction guidance.
