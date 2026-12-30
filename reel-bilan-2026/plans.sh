#!/bin/bash
# Étalonne un plan : plans.sh nom source début durée [cadrage 0-1] [vitesse] [luminosité]   (même grade pour toute la vidéo)
ffmpeg -nostdin -y -v error -threads 2 -ss $3 -i "$2" -t $4 -vf "crop='min(iw,ih*9/16)':ih:'(iw-ow)*${5:-.5}':0,scale=1080:1920:flags=lanczos,setpts=${6:-1}*(PTS-STARTPTS),fps=30,eq=contrast=1.07:saturation=.84:brightness=${7:--.03},colorbalance=rs=-.03:bs=.045:rh=.02:bh=-.02,vignette=PI/5" -t $4 -an -c:v libx264 -preset veryfast -crf 15 -g 15 -pix_fmt yuv420p assets/plans/$1.mp4
