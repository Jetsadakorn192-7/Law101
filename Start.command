#!/bin/zsh
cd "${0:A:h}"
(sleep 2; open http://localhost:8765) &
python3 server.py
