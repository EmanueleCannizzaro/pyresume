#!/bin/bash

rm ../build/ec_*

cp -R ../pyresume /home/emanuele/.conda/envs/py310/lib/python3.10/site-packages/

rm ./ec_*.*
pyresume create tex ~/gdrive/eeee/emanuele/cv/ec.yaml fortysecondscv
# sidebarleft
# classic example_cv fortysecondscv infographics infographics2_en infographics2_fr modern resume rows sidebar sidebarleft twentysecondscv two_column

for i in *.tex;
do
  lualatex --synctex=1 --interaction=nonstopmode --output-dir=../build $i
done

rm ../build/*.aux ../build/*.log ../build/*.out ../build/*.synctex.gz
okular ../build/*.pdf &
