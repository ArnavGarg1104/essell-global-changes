#!/bin/zsh
cd "${0:A:h}" || exit 1
python3 build_site.py || exit 1
echo "Essell Global preview: http://127.0.0.1:8765/"
echo "Licensed Brands: http://127.0.0.1:8765/license-exclusive-brands/"
echo "Keep this Terminal window open while reviewing. Press Control-C to stop."
python3 -m http.server 8765 --bind 127.0.0.1
