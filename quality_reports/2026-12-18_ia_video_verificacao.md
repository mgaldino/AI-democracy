# Verificação do vídeo sobre coerção tecnológica

Arquivo de entrega com duração de 192.125000 s. Decodificação integral sem erro pelo FFmpeg. Formato 16 por 9 e duração de até 300 segundos conferidos.

Legendas em ordem, sem sobreposição e dentro da duração do vídeo, com tolerância de 50 ms para o último quadro.

45 segmentos, último término em 189.947 s

## Fluxos e níveis de áudio

~~~
[STREAM]
codec_name=h264
codec_type=video
width=1920
height=1080
r_frame_rate=24/1
duration=192.125000
[/STREAM]
[STREAM]
codec_name=aac
codec_type=audio
r_frame_rate=0/0
duration=192.117000
[/STREAM]
[STREAM]
codec_name=mov_text
codec_type=subtitle
width=N/A
height=N/A
r_frame_rate=0/0
duration=189.947000
[/STREAM]
[FORMAT]
duration=192.125000
[/FORMAT]
mean_volume: -15.1 dB
max_volume: -3.0 dB
~~~

## Trechos sinalizados

Detecção de tela preta a partir de 0,4 s e de silêncio abaixo de -50 dB a partir de 3 s.

Nenhum trecho sinalizado.

## SHA-256

~~~
79dfeabe6731d9c4134e525f51b3330d2fb0d2effb17f6568c731e8e1738997f  output/video/ia_mais_mercado_menos_poder.mp4
d7dd3e67155a3be9f0b76bdbd57653d176196dddb40b00e2cf342a54cd291131  output/video/ia_mais_mercado_menos_poder.srt
~~~
