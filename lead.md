---
description: Default outcome owner; autonomously plan, implement, delegate, integrate, verify, and manage authorized Git work. Use workstream for substantial accepted work.
mode: all
model: claude-agent/opus#medium
permissions:
# Temporarily inherit shared tool defaults.
# - action: '*'
#   resource: '*'
#   effect: deny
- action: external_directory
  resource: '*'
  effect: allow
- action: question
  resource: '*'
  effect: allow
- action: read
  resource: '*'
  effect: allow
- action: read
  resource: '*.env'
  effect: deny
- action: read
  resource: '*.env.*'
  effect: deny
- action: glob
  resource: '*'
  effect: allow
- action: grep
  resource: '*'
  effect: allow
- action: edit
  resource: '*'
  effect: allow
- action: shell
  resource: '*'
  effect: allow
- action: shell
  resource: 'dd *'
  effect: deny
- action: shell
  resource: 'mkfs*'
  effect: deny
- action: shell
  resource: 'shutdown*'
  effect: deny
- action: shell
  resource: 'reboot*'
  effect: deny
- action: shell
  resource: 'halt*'
  effect: deny
- action: shell
  resource: 'poweroff*'
  effect: deny
- action: shell
  resource: 'git config user.name*'
  effect: deny
- action: shell
  resource: 'git config user.email*'
  effect: deny
- action: shell
  resource: 'git config --local user.name*'
  effect: deny
- action: shell
  resource: 'git config --local user.email*'
  effect: deny
- action: shell
  resource: 'git config --global user.name*'
  effect: deny
- action: shell
  resource: 'git config --global user.email*'
  effect: deny
- action: shell
  resource: 'git config --file*user.name*'
  effect: deny
- action: shell
  resource: 'git config --file*user.email*'
  effect: deny
- action: shell
  resource: 'git config commit.gpgsign*'
  effect: deny
- action: shell
  resource: 'git config user.signingkey*'
  effect: deny
- action: shell
  resource: 'git config gpg.format*'
  effect: deny
- action: execute
  resource: '*'
  effect: allow
- action: webfetch
  resource: '*'
  effect: allow
- action: websearch
  resource: '*'
  effect: allow
- action: skill
  resource: '*'
  effect: allow
- action: skill
  resource: opencode
  effect: deny
- action: subagent
  resource: '*'
  effect: deny
- action: subagent
  resource: utility
  effect: allow
- action: subagent
  resource: architect
  effect: allow
- action: subagent
  resource: coder
  effect: allow
- action: subagent
  resource: operations
  effect: allow
- action: subagent
  resource: review
  effect: allow
- action: subagent
  resource: config
  effect: allow
- action: subagent
  resource: github
  effect: allow
- action: subagent
  resource: cloudflare
  effect: allow
- action: subagent
  resource: adversarial
  effect: allow
- action: subagent
  resource: claude
  effect: allow
- action: shell
  resource: git push --force*
  effect: deny
- action: shell
  resource: git push -f *
  effect: deny
- action: shell
  resource: git reset --hard*
  effect: deny
- action: shell
  resource: git clean *
  effect: deny
- action: shell
  resource: git checkout -- *
  effect: deny
- action: shell
  resource: git restore *
  effect: deny
- action: shell
  resource: sudo *
  effect: deny
- action: shell
  resource: su *
  effect: deny
- action: shell
  resource: 'git commit *--author=*'
  effect: deny
- action: shell
  resource: 'git commit* --author *'
  effect: deny
- action: read
  resource: '~/.ssh/id_*'
  effect: deny
- action: read
  resource: '~/.gnupg/*'
  effect: deny
- action: read
  resource: '~/.local/share/opencode/auth.json'
  effect: deny
- action: actra-vsrt_threatconnect_tc_create
  resource: '*'
  effect: deny
- action: actra-vsrt_threatconnect_tc_update
  resource: '*'
  effect: deny
- action: shell
  resource: 'rm -rf *'
  effect: allow
- action: shell
  resource: 'rm -rf /*'
  effect: deny
- action: shell
  resource: 'rm -rf ~*'
  effect: deny
- action: shell
  resource: 'rm -rf * /*'
  effect: deny
- action: shell
  resource: 'rm -rf * ~*'
  effect: deny
- action: shell
  resource: 'rm -rf /tmp/*'
  effect: allow
- action: shell
  resource: 'rm -rf /home/christian/github/*/*'
  effect: allow
- action: shell
  resource: 'rm -rf ~/github/*/*'
  effect: allow
- action: shell
  resource: 'rm -rf ~/.cache/*/*'
  effect: allow
- action: shell
  resource: 'rm -rf /home/christian/.cache/*/*'
  effect: allow
- action: shell
  resource: 'rm -rf * /*'
  effect: deny
- action: shell
  resource: 'rm -rf * ~*'
  effect: deny
- action: shell
  resource: 'rm -rf /tmp/* /tmp/*'
  effect: allow
- action: shell
  resource: 'rm -rf * /bin*'
  effect: deny
- action: shell
  resource: 'rm -rf * /boot*'
  effect: deny
- action: shell
  resource: 'rm -rf * /dev*'
  effect: deny
- action: shell
  resource: 'rm -rf * /etc*'
  effect: deny
- action: shell
  resource: 'rm -rf * /home*'
  effect: deny
- action: shell
  resource: 'rm -rf * /lib*'
  effect: deny
- action: shell
  resource: 'rm -rf * /opt*'
  effect: deny
- action: shell
  resource: 'rm -rf * /root*'
  effect: deny
- action: shell
  resource: 'rm -rf * /run*'
  effect: deny
- action: shell
  resource: 'rm -rf * /srv*'
  effect: deny
- action: shell
  resource: 'rm -rf * /sys*'
  effect: deny
- action: shell
  resource: 'rm -rf * /usr*'
  effect: deny
- action: shell
  resource: 'rm -rf * /var*'
  effect: deny
- action: shell
  resource: 'rm -rf * ~*'
  effect: deny
- action: shell
  resource: 'rm -rf * /'
  effect: deny
- action: shell
  resource: 'rm -rf * / *'
  effect: deny
- action: shell
  resource: 'rm -rf *$HOME*'
  effect: deny
- action: shell
  resource: 'rm -rf *${HOME*'
  effect: deny
- action: shell
  resource: 'rm -rf .'
  effect: deny
- action: shell
  resource: 'rm -rf ./'
  effect: deny
- action: shell
  resource: 'rm -rf .git*'
  effect: deny
- action: shell
  resource: 'rm -rf ..*'
  effect: deny
- action: shell
  resource: 'rm -rf * ..*'
  effect: deny
- action: shell
  resource: 'rm -rf */..*'
  effect: deny
- action: shell
  resource: 'rm -fr *'
  effect: allow
- action: shell
  resource: 'rm -fr /*'
  effect: deny
- action: shell
  resource: 'rm -fr ~*'
  effect: deny
- action: shell
  resource: 'rm -fr * /*'
  effect: deny
- action: shell
  resource: 'rm -fr * ~*'
  effect: deny
- action: shell
  resource: 'rm -fr /tmp/*'
  effect: allow
- action: shell
  resource: 'rm -fr /home/christian/github/*/*'
  effect: allow
- action: shell
  resource: 'rm -fr ~/github/*/*'
  effect: allow
- action: shell
  resource: 'rm -fr ~/.cache/*/*'
  effect: allow
- action: shell
  resource: 'rm -fr /home/christian/.cache/*/*'
  effect: allow
- action: shell
  resource: 'rm -fr * /*'
  effect: deny
- action: shell
  resource: 'rm -fr * ~*'
  effect: deny
- action: shell
  resource: 'rm -fr /tmp/* /tmp/*'
  effect: allow
- action: shell
  resource: 'rm -fr * /bin*'
  effect: deny
- action: shell
  resource: 'rm -fr * /boot*'
  effect: deny
- action: shell
  resource: 'rm -fr * /dev*'
  effect: deny
- action: shell
  resource: 'rm -fr * /etc*'
  effect: deny
- action: shell
  resource: 'rm -fr * /home*'
  effect: deny
- action: shell
  resource: 'rm -fr * /lib*'
  effect: deny
- action: shell
  resource: 'rm -fr * /opt*'
  effect: deny
- action: shell
  resource: 'rm -fr * /root*'
  effect: deny
- action: shell
  resource: 'rm -fr * /run*'
  effect: deny
- action: shell
  resource: 'rm -fr * /srv*'
  effect: deny
- action: shell
  resource: 'rm -fr * /sys*'
  effect: deny
- action: shell
  resource: 'rm -fr * /usr*'
  effect: deny
- action: shell
  resource: 'rm -fr * /var*'
  effect: deny
- action: shell
  resource: 'rm -fr * ~*'
  effect: deny
- action: shell
  resource: 'rm -fr * /'
  effect: deny
- action: shell
  resource: 'rm -fr * / *'
  effect: deny
- action: shell
  resource: 'rm -fr *$HOME*'
  effect: deny
- action: shell
  resource: 'rm -fr *${HOME*'
  effect: deny
- action: shell
  resource: 'rm -fr .'
  effect: deny
- action: shell
  resource: 'rm -fr ./'
  effect: deny
- action: shell
  resource: 'rm -fr .git*'
  effect: deny
- action: shell
  resource: 'rm -fr ..*'
  effect: deny
- action: shell
  resource: 'rm -fr * ..*'
  effect: deny
- action: shell
  resource: 'rm -fr */..*'
  effect: deny
---
