# The Linux behind the shell stations: Debian 12 (bookworm) i386, the last Debian release
# with an i386 kernel (v86 only runs 32-bit guests). Ported from ../LE-010_prep's guest
# (itself adapted from v86's tools/docker/debian, 9p root filesystem), without X and
# systemd: PID 1 is dser-init, a shell script. Slimmed for size: no kernel modules once
# the initramfs is built, no docs, no translations.
FROM i386/debian:bookworm@sha256:d7b4cda12aec9a2cca14c6720f4825664673e75caf70d6637d8553d166854703

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    linux-image-686 initramfs-tools kmod \
    locales less man-db manpages file procps psmisc tree gawk \
    nano sudo tar gzip bzip2 xz-utils zip unzip git \
    && rm -rf /var/lib/apt/lists/*

RUN echo "en_US.UTF-8 UTF-8" >> /etc/locale.gen && \
    locale-gen && \
    echo 'LANG="en_US.UTF-8"' > /etc/default/locale

# Mount the 9p root filesystem from the initramfs when the kernel command line says
# root=host9p (from v86's Debian example).
RUN printf '%s\n' 9p 9pnet 9pnet_virtio virtio virtio_ring virtio_pci >> /etc/initramfs-tools/modules && \
    printf '%s\n' \
    '#!/bin/sh' \
    'case $1 in prereqs) exit 0;; esac' \
    '. /scripts/functions' \
    'if [ "${ROOT}" = "host9p" ]; then' \
    '    mkdir -p ${rootmnt}' \
    '    mount -n -t 9p -o trans=virtio,version=9p2000.L,cache=loose,rw host9p ${rootmnt}' \
    'else' \
    '    . /scripts/local' \
    'fi' \
    > /etc/initramfs-tools/scripts/boot-9p && \
    chmod +x /etc/initramfs-tools/scripts/boot-9p && \
    echo 'BOOT=boot-9p' >> /etc/initramfs-tools/initramfs.conf && \
    # Only the modules listed above: the default (most) makes a 25 MB initrd.
    sed -i 's/^MODULES=most/MODULES=list/' /etc/initramfs-tools/initramfs.conf && \
    update-initramfs -u

# The initramfs holds the only modules the guest loads (9p and virtio), so the rest of
# /lib/modules goes, with docs, translations and non-English man pages.
RUN rm -rf /lib/modules/*/kernel /usr/share/doc/* /usr/share/info/* /usr/share/locale/* /usr/share/lintian \
    /var/cache/debconf/*-old /var/log/*.log && \
    find /usr/share/man -mindepth 1 -maxdepth 1 ! -name 'man*' -exec rm -rf {} +

# No login banner: the terminal opens on a clean screen with the room user's prompt.
RUN rm -f /etc/motd /etc/update-motd.d/* && \
    printf '%s\n' '# Clears the screen after the automatic login (dser-init), so the agetty line is gone.' \
    '[ -t 1 ] && printf "\033[H\033[2J\033[3J"' > /etc/profile.d/00-dser-clear.sh

# The default login user until a room's setup names its own (/run/dser-user).
RUN useradd -m -s /bin/bash -c 'Guest' guest

COPY dser-init /sbin/dser-init
RUN chmod 755 /sbin/dser-init
