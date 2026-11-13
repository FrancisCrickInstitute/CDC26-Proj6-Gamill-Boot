#!/usr/bin/env bash
# ssh wrapper reusing one control connection (NEMO resets bursts of new connections)
exec ssh -o ControlMaster=auto -o ControlPath=~/.ssh/b5cm -o ControlPersist=6h nemo "$@"
