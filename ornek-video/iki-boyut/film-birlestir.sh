#!/bin/bash
# kareler/ + sesler -> fener-kasabasi-2b.mp4
cd "$(dirname "$0")/.."; ffmpeg -v error -y -framerate 24 -i iki-boyut/kareler/%05d.jpg -i ses/anlatim.wav -i ses/muzik.wav -i ses/efekt.wav -filter_complex "
[0:v]ass=altyazi.ass:fontsdir=font,format=yuv420p[v];
[1:a]aformat=channel_layouts=stereo,highpass=f=80,equalizer=f=3200:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,asplit=2[s][k];
[2:a]volume=0.24[m];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=30:release=450[md];[3:a]volume=0.42[f];
[s][md][f]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 20 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest iki-boyut/fener-kasabasi-2b.mp4
