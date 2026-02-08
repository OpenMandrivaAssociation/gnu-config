#!/bin/sh
curl -Ls https://git.savannah.gnu.org/cgit/config.git/atom/ |grep -m1 '<updated>' | sed 's/<[^>]*>//g' |sed -e 's,Z$,,;s,[-T:],.,g;s,\+.*,,'
