#!/bin/sh
V="$(./check-update.sh)"
git clone --depth 1 https://https.git.savannah.gnu.org/git/config.git
cd config
git archive --prefix gnu-config-$V/ -o ../gnu-config-$V.tar HEAD
cd ..
rm -rf config
xz -9ef gnu-config-$V.tar
