#!/bin/bash
# Remove system dirs erroneamente copiados para /opt/spool-control/
# A chave privada vem do agente SSH (Bitwarden): so' o ssh.exe/scp.exe do Windows falam com ele; no Mac/Linux
# vale o ssh do PATH. `-i <.pub>` + IdentitiesOnly pede ao agente exatamente aquela chave.
SSH=ssh; SCP=scp
[ -x /c/Windows/System32/OpenSSH/ssh.exe ] && SSH=/c/Windows/System32/OpenSSH/ssh.exe
[ -x /c/Windows/System32/OpenSSH/scp.exe ] && SCP=/c/Windows/System32/OpenSSH/scp.exe
# O Git Bash reescreve argumento que comeca com '/' ao chamar .exe nativo: desligado SO' na chamada.
ssh_() { MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' "$SSH" "$@"; }
scp_() { MSYS_NO_PATHCONV=1 MSYS2_ARG_CONV_EXCL='*' "$SCP" "$@"; }
winpath() { if command -v cygpath >/dev/null 2>&1; then cygpath -w "$1"; else printf '%s' "$1"; fi; }
KEY="$HOME/.ssh/claude_proxmox.pub"
[ -f "$KEY" ] || { echo "chave nao disponivel: $KEY nao existe." >&2; exit 1; }
SSH_OPT=(-i "$(winpath "$KEY")" -o IdentitiesOnly=yes)
ssh_ "${SSH_OPT[@]}" claude@10.1.0.16 \
  "sudo /usr/sbin/pct exec 117 -- bash -c '
    cd /opt/spool-control
    rm -rf bin boot dev etc home lib lib64 lost+found media mnt opt proc root run sbin srv sys tmp usr var
    echo "Limpeza concluída"
    df -h /
    ls /opt/spool-control/
  '"
