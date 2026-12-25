# Mi Raspberry

Medido el 24 de diciembre de 2026, al montar el taller.

| Dato | Valor | ¿Vale? |
|---|---|---|
| Modelo | Raspberry Pi 5 Model B Rev 1.0 | Sí |
| Sistema | aarch64, 64 bits | Sí |
| Python | 3.13.5 | Sí |
| Memoria | 7,9 GB (unos 4,5 GB disponibles con lo que ya había abierto) | Sí |
| Disco libre | 33,5 GB | Sí |
| `get_throttled` | `throttled=0x0`: sin problemas de corriente ni de calor | Sí |
| Programas del sistema | git, ffmpeg, python3-venv y las librerías EGL ya estaban instalados; no hizo falta `sudo` | Sí |

## Lo que dijo el comprobador

- `TALLER LISTO`.
- Física: el índice con orden de 60 grados se queda en 59,1, igual que en el ordenador normal.
- 2 segundos de la mano se calculan en 0,02 segundos de reloj.
- Dibujo: el modo **EGL normal** funciona, a 0,01 segundos por foto de 480 x 360. No hace falta cambiar la celda 1 de los cuadernos.

## Cuadernos del tema 0.1

- P0.1: `HITO 0.1 SUPERADO`, en 14 segundos.
- C0.1: sin errores, en 5 segundos. Los avisos `Nan, Inf or huge value in QACC` salen a propósito, en la prueba de pasos de 30 y 50 milésimas.
- Cronómetro de C0.1: en esta Raspberry la mano vive **87 veces** más deprisa que el reloj. El cuaderno entregado dice 152, que es la cifra del ordenador x86 donde se generó.
