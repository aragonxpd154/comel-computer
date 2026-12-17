#!/bin/sh
# Refaz as imagens do README (rodar de dentro desta pasta, depois de python3 cenas.py).
set -e
O=../imagens
node fotografar.mjs cenas/caixa-explodida.glb $O/caixa-explodida.png -120,330,280,83,66,30
node fotografar.mjs cenas/caixa-fechada.glb $O/caixa-traseira.png 200,-330,190,83,66,12
node fotografar.mjs cenas/caixa-fechada.glb $O/caixa-frente.png -90,370,190,83,66,15
node fotografar.mjs cenas/caixa-aberta.glb $O/caixa-aberta.png 40,330,330,83,66,0
node fotografar.mjs cenas/joystick.glb $O/joystick.png -70,-320,270,100,62,40
node fotografar.mjs cenas/joystick-explodido.glb $O/joystick-explodido.png -90,-340,320,100,62,60
node fotografar.mjs cenas/joystick-aberto.glb $O/joystick-placa.png 146,40,170,146,105,12
node fotografar.mjs cenas/joystick-aberto.glb $O/joystick-traseira.png 260,330,150,140,110,18
