#!/bin/bash
# birlestir.sh KARE_KLASORU -> 2B video ve 3B ile yan yana karsilastirma
ffmpeg -v error -y -framerate 24 -i $1/%05d.jpg -ss 15.912 -t 8.08 -i ../fener-kasabasi.mp4 -filter_complex "[0:v]ass=altyazi.ass:fontsdir=../font,format=yuv420p[v];[1:a]afade=t=in:d=0.05,afade=t=out:st=7.85:d=0.23[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset slow -c:a aac -b:a 192k -movflags +faststart -t 8.08 deneme-2b.mp4
ffmpeg -v error -y -ss 15.912 -t 8.08 -i ../fener-kasabasi.mp4 -i deneme-2b.mp4 -filter_complex "[0:v]fps=24,scale=720:-2,setsar=1[a];[1:v]fps=24,scale=720:-2,setsar=1[b];[a][b]hstack,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -crf 19 -c:a copy -movflags +faststart karsilastirma-3b-2b.mp4
