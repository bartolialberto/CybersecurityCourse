# Hacking Lab - Setup

This page briefly describes the tools that we will use and their installation on a local machine.

For executing the suggested activities you need:

1. VirtualBox (or another hypervisor) installed.
2. Some minimal (really minimal) familiarity with virtual machines and VirtualBox usage.
3. Two VMs installed, one acting as _attacker_ machine (Kali Linux) and the other acting as _attacked_ machine (_metasploitable3_) . 

You can find compact instructions for installing everyting on Windows [below](#hacking-lab-setup-on-windows), but make sure you understand the overall scenario.

**IMPORTANT (March 2024)** The lab requires the `NAT Network` VirtualBox configuration. It seems that this configuration does _not_ work with the latest VirtualBox version (7.1.6) on the latest Windows 11 build. Download and install VirtualBox 7.1.4.

## Attacker machine

This document assumes that the attacker uses Kali Linux. All the suggested attack tools are already installed in Kali.

Kali can be used in one of these ways:

1. _Native operating system_. This is the less hardware-demanding option. In this case the network configuration for the metasploitable3 VM is more complex (see below).
2. _VM in VirtualBox_. This is the scenario used as a reference in this document.  Many websites describe how to install a Kali VM on VirtualBox (see also section [Useful links](#references) below).
3. _VM in WSL2 (Windows subsystem for Linux)_. This is similar to 2 except that some of the suggested attack tools (e.g., metasploit, hashcat) will have to be installed separately, because the Kali distribution available for WSL2 is a minimal distribution that does not include these tools.

[Parrot OS](https://www.parrotsec.org/) is an alternative to Kali. It is a Linux distribution very similar to Kali that requires less memory and less secondary storage.

## Attacked machine (target)

[Metasploitable3](https://github.com/rapid7/metasploitable3) is a freely available virtual machine (VM) that contains a number of security vulnerabilities and has been designed for learning purposes. It comes in two flavors: Linux Ubuntu and Windows Server 2008.

This document assumes metasploitable3 Windows Server 2008, running on [VirtualBox](https://www.virtualbox.org/). In order to follow the exercises suggested in this document, there is no need to obtain the Linux Ubuntu version. 

In order to create a metasploitable3 VM, one can either download a prebuilt image already configured for VirtualBox or construct one. Instructions can be found in [this Github repository](https://github.com/rapid7/metasploitable3) (_**IMPORTANT (March 2025)**: the download link in the Github repo is obsolete; the correct download link is [this one](https://portal.cloud.hashicorp.com/vagrant/discover/rapid7/)_). Downloading a prebuilt image configured for VirtualBox is simpler and quicker (“quick start” in the Github repo); however, in this case the Windows Server VM will warn that the 30 days evaluation period has elapsed and the Windows copy is not genuine.

## VirtualBox configuration 

My suggested configuration is as follows:

- VirtualBox
- Metasploitable3 Windows VM as attacked machine.
- Kali (or Parrot OS) VM as attacker machine.

Both VMs should be configured as “NAT network” and part of the same network. With this network configuration the VMs (guests) will be able to communicate between themselves. Their servers will not be reachable from the PC running VirtualBox (host) nor from the external network. The VMs will be able to access the host and the external network as clients.

Special cases:

- A better network configuration for the VMs would be “internal network” with both VMs connected to the same (internal) network. In this way, the VMs would be fully isolated from the host and from the external network. Configuring the metasploitable3 VM for this network configuration is more difficult, though, because the scripts available in the Github repository configure the VM for the “NAT network” case and would have to be modified (which is not straightforward).
- If the attacker machine is not a VM running on VirtualBox (that is, options 1 or 3 above) the VirtualBox network configuration for metasploitable3 should enable “port forwarding”, to make their services visible to the attacker (i.e., to make the servers on the guest o.s. reachable from the host o.s.). There are many ports that will have to be enabled. To find the corresponding list, search for “metasploitable3 enumeration” or a similar term.


## Virtual Machines and VirtualBox in a nutshell

### Virtual Machines

A _virtual machine (VM)_ is a computer emulated in software. This computer has a filesystem, RAM memory, keyboard, network interfaces and so on. All these resources are emulated in software by a dedicated program called _hypervisor_. The hypervisor runs on a (real) computer. [VirtualBox](https://www.virtualbox.org/), discussed in more detail below, is a freely available hypervisor that can run on Windows, Linux, MacOS.

A VM runs an operating system, like any other computer. Creation, bootstrap and shutdown of a VM is done through the hypervisor. 

For example, you could run VirtualBox on Windows and then have a Linux VM running on that VirtualBox. You could have many VMs defined in VirtualBox and run them at different times. You may also run several VMs simultaneously, the performance being obviously limited by the hardware resources of the machine that runs the hypervisor.

Before creating a VM you need a file in ISO format containing the installation image of an operating system. This file must be stored on the machine where the hypervisor runs. The first time you launch the VM you install the operating system on that VM from this image.

While a VM is running, its screen will be shown in a window of the machine where the hypervisor runs. Upon a bootstrap, all the permanent state of the VM (files, configurations) will be the same as it was upon the last shutdown. 

The filesystem of a VM, as well as any secondary storage required by its operating system, is stored on the filesystem of the machine that runs the hypervisor, in a (large) file managed by the hypervisor itself.

Resources of VMs are fully isolated from each other, like real machines. For example, a malware on a VM may encrypt the entire filesystem of that VM; it cannot operate on files of other VMs or on files of the machine that runs the hypervisor. The technical details for ensuring this isolation, implemented through the hypervisor, are very complex.

Each VM is called _guest_; the physical machine that runs the hypervisor is called _host_.

![dca876c557b5b5ca32670650150bec31.png](../_resources/dca876c557b5b5ca32670650150bec31-1.png)

_VirtualBox. Two VMs defined, both not running._

![9526e92b81c3216a65eb71b63c3e1811.png](../_resources/9526e92b81c3216a65eb71b63c3e1811-1.png)

_Two VMs running on a Windows PC. Kali VM on the left (desktop shows a shell window and a Wireshark window), Metasploitable3 Windows Server 2008 on the right (desktop shows a shell window and a file explorer window)._

### Networks in VirtualBox 

In VirtualBox each VM can have up to 4 _network interfaces_. Usually, each interface has a private IP address, dynamically allocated by a DHCP server implemented by VirtualBox.

The VMs defined in a given VirtualBox installation can be organized in many different networking architectures, by associating each network interface with one of the available _networking modes_. This operation is done through the “Network settings” of the VM.  Networking modes in VirtualBox are quite complex, we provide here only the background necessary for the  [Hacking Lab](Hacking Lab Tools.md).

By default, a VM uses one network interface in “NAT mode” (this configuration is described at the end of this section).

The default configuration is _not_ suggested for the [Hacking Lab](Hacking Lab Tools.md).
The suggested configuration is:

- network interface of each VM in “NAT network mode”;
- one "NAT network" defined in VirtualBox (VirtualBox requires each such network to have a name; I have used "NATNetwork" in the screenshot below);
- both VMs connected to that network (see next image).

![3b74ad605dd5cf3c5fc99d5f18320178.png](../_resources/3b74ad605dd5cf3c5fc99d5f18320178-1.png)

_Network settings of the Kali VM. Those of the metasploitable3 VM are identical._

With this configuration, 

- Each VM has client access to the host _and_ to the external network, through a NAT module implemented by VirtualBox.
- VMs _can_ communicate between themselves.

![b2b3102d2063f038d51af66ac3cff2d1.png](../_resources/b2b3102d2063f038d51af66ac3cff2d1-1.png)

_NAT network (two VMs connected to the same network)._

With the default network configuration (_not_ suggested), each VM is in "NAT mode". In this way VMs _cannot_ communicate between themselves. Furthermore:

- All VMs are given the same IP address and the respective default gateways all have the same IP address.
- Server access to a VM is possible only by enabling _port forwarding_ in the NAT module of VirtualBox. Port forwarding defines whether a given port number is managed by the host or by one of the VMs. Port forwarding is defined in the network settings of each VM rather than globally. If a given port number is forwarded to multiple VMs then malfunctioning will occur (usually the traffic will reach only the VM that starts first).

![33d6f3360a4f495f2aedbf05bdc8c751.png](../_resources/33d6f3360a4f495f2aedbf05bdc8c751-1.png)

_NAT mode (default)._  

## Hacking Lab Setup on Windows

_(Courtesy of Mauro Farina)_

### Metasploitable3

1. Download and install Vagrant (260 MB download): [https://developer.hashicorp.com/vagrant/docs/installation](https://developer.hashicorp.com/vagrant/docs/installation)

    - Approx. 260 MB download
   
2. Once installed:
    
    ```bash
    # Windows
    mkdir metasploitable3-workspace
    cd metasploitable3-workspace
    Invoke-WebRequest -Uri "https://raw.githubusercontent.com/rapid7/metasploitable3/master/Vagrantfile" -OutFile "Vagrantfile"
    
    # Linux
    mkdir metasploitable3-workspace
    cd metasploitable3-workspace
    curl -O https://raw.githubusercontent.com/rapid7/metasploitable3/master/Vagrantfile
    ```
    
3. To create the Metasploitable Windows Server VM, run
    
    ```bash
    vagrant up win2k8
    ```
    
4. Once that’s done, you should see a metasploitable3 VM within Oracle VM VirtualBox
5. Windows Server VM username/pwd: vagrant/vagrant

### Kali Linux

1. Download Kali Linux VM image [https://www.kali.org/get-kali/#kali-virtual-machines](https://www.kali.org/get-kali/#kali-virtual-machines)

    - 3 GB download

2. Extract files
 
    - might take a couple of minutes

3. Move folder to `C:/users/YOUR_NAME/VirtualBox VMs`
4. From **Oracle VM VirtualBox**: Add → kali-linux-folder → file *.vbox*
5. Kali Linux VM user/pwd: kali/kali

### VM VirtualBox - Create NAT Network

1. File → Tools → Network Manager
2. NAT Networks
3. Create

## Hacking Lab Setup on MacOS

Installation instructions for Kali Linux on VirtualBox

_Courtesy of Anna Guccione_

### Download and Prepare the ISO

- Download the Kali Linux ISO (Apple Silicon ARM64) from the official website.
- Save it in the directory: `/Users/name/VirtualBox VMs/` (replace `name` with your actual username).

### Create a New Virtual Machine

- Open VirtualBox and click &quot;New&quot; to create a new VM.
- Follow the setup process and configure the VM according to your needs.

![img.png](img.png)

![img_1.png](img_1.png)

![img_2.png](img_2.png)

### Configure Optical Drive

- Go to Settings-Storage.
- Select the empty optical disk and import the downloaded Kali Linux ISO.

![img_3.png](img_3.png)

### Start the Virtual Machine

- Launch the VM. The Kali Linux installation menu will appear.
- Select Graphical Install and follow the installation steps:

    - Enter the hostname, username, and password.
    - Configure disk partitions as needed.
    - Complete the installation process.

### Boot from UEFI Interactive Shell

- After installation, the VM may boot into the UEFI Interactive Shell instead of Kali Linux.
- Enter the following command to boot manually:
`FS0:\EFI\kali\grubaa64.efi`
- If the file is not found, navigate through the directories to locate the correct .efi file and adjust the path accordingly.

### Automate the Boot Process

To ensure Kali Linux boots automatically:
 
- In the UEFI Shell, type: `FS0:` and press Enter.
- Then create a startup script by typing:
`edit startup.nsh`
- In the editor, add the following line:
`FS0:\EFI\kali\grubaa64.efi`
- Save (ctrl + S and press Enter) and exit (ctrl + Q).
- Restart the VM, and it should now boot directly into Kali Linux.

## References

- VirtualBox network configuration [manual](https://www.virtualbox.org/manual/ch06.html).
- Guides and tutorials on VirtualBox network configuration: [one](https://www.nakivo.com/blog/virtualbox-network-setting-guide/) and [two](https://fabian-voith.de/2020/04/21/understanding-virtualbox-networking-schemes-to-set-up-a-good-and-safe-lab/).
- [Installing Kali Linux on a VM on VirtualBox](https://www.nakivo.com/blog/how-to-install-kali-linux-on-virtualbox/).
- [WSL2 (Windows Linux Subsystem): best practice](https://learn.microsoft.com/en-us/windows/wsl/setup/environment) and [Kali Metapackages](https://www.kali.org/docs/general-use/metapackages/).

For Kali on MacOS:

- [Install Kali Linux on Mac (M1, M2, M3, M4) - Run Kali Linux on Apple Silicon Using VirtualBox](https://youtu.be/mWPPmaOXnrI?si=1pMUkKIkfVjAvisW) 
- [Virtualbox UEFI Shell startup.nsh Error Fixed](https://www.youtube.com/watch?v=A3z64QUTJsM&amp;t=293s) 
