# Plan de AliadaOS

Escrito el 2027-01-01. Es un plan: lo que ya está hecho se dice. Lo marcado con (P) es propuesta y lo decide el usuario.

## Qué es

Una distribución hecha con DashOS para quien quiere el Amiga en un ordenador de hoy. Se enciende y ya es así: su aspecto, su manera de
trabajar y sus programas, sin configurar nada.

Lo que ha dicho el usuario y manda aquí:

- "Dar vida a tu ordenador": que vaya bien en equipos modestos y viejos (2026-12-05).
- Sencillo como AmigaOS, para quien lo usa (2026-11-14).
- Todo es una caja, y usarlo a diario en vez de Linux (2026-12-05).
- "La idea orientada a Amiga", en su propio repositorio y sobre el kernel de DashOS (2027-01-01).

## En qué se distingue de DashOS a secas

DashOS pone las piezas. AliadaOS elige y viste. Si algo hace falta en las dos, se hace en DashOS.

| | DashOS | AliadaOS |
|---|---|---|
| Para quién | Quien quiere probar el sistema o hacer el suyo | Quien quiere usarlo y viene del Amiga |
| Aspecto de serie | Claro, con los colores sacados del fondo | Zafiro, el tema al estilo de AmigaOS 4, con su fondo |
| Otros temas | Los que traiga | Los mismos, con los del Amiga los primeros: el de Magic WB y el de MorphOS |
| Programas | Los del sistema | Además Hangar, y los nuestros según estén: Chipnotik, Tachyon, Titán Kaizark |
| Dock de serie | El de DashOS | (P) Archivos, Shell, Tachyon, Chipnotik, Hangar, Monitor y Ajustes, como en los bocetos |
| Caja Amiga | La lleva | La lleva, y es lo primero que se cuida |
| Nombre | DashOS | AliadaOS, y debajo "hecho con DashOS" |
| Clave y canales | Los suyos | Los suyos, aparte |

## Qué lleva de serie

- **Todo lo de la receta de PC de DashOS**: 35 servicios. De momento no se quita ni se añade ninguno.
- **La caja Amiga**, con las bibliotecas propias de DashOS y la ROM libre de AROS para la máquina entera. Sin Kickstart ni AmigaOS: no se
  pueden repartir. Quien tenga los suyos, los pone.
- **La caja Linux**, porque hace falta para usarlo a diario. Con menos de 2 GB no arranca (decisión del 2026-11-15).
- **El disco**: fondos, tema, iconos, dock y ajustes de serie propios.

**Qué arranca**: lo mismo que en DashOS y en el mismo orden. Se cambiará pieza a pieza solo si hay un motivo, y el motivo se apunta en la
receta.

## Cómo está montado

```
recipes/aliadaos-pc.toml   la receta: parte de la pc.toml de DashOS y dice solo lo que cambia
disk/                      lo que se pone encima de SYS: (fondos, ajustes de serie...)
dashos.commit              sobre qué DashOS está hecha; se comprueba antes de componer
docs/                      este plan, la propuesta del disco y la marca
```

Aquí no hay código del sistema. Si hace falta cambiar una pieza, se pide a DashOS.

Comprobado el 2027-01-01 contra la rama `sistema-recetas` de DashOS (41daa997): una receta de tres líneas que parte de `pc.toml` y solo cambia
el nombre da un fichero igual byte a byte que el de DashOS. Se compuso con programas de dos ramas distintas, así que vale para el formato. No
se ha arrancado.

Para A0 no se parte de ese commit, que falló su batería: se usa 02931617, de la misma rama, cuando pase la suya (dicho por dashos-paquetes).

## Fases

| Fase | Qué | Acaba cuando | Espera a |
|---|---|---|---|
| **A0. La misma máquina, desde aquí** | La receta, `dashos.commit` y una orden que lo compone | El fichero sale igual que el de DashOS y arranca en QEMU hasta la pantalla de entrada | Que pase la batería de `sistema-recetas` |
| **A1. Su disco** | `disk/` con el tema, el fondo, el dock y los ajustes | Arranca ya vestida, y la única diferencia con el disco de DashOS es nuestra carpeta | El disco en la receta ([disco.md](disco.md)) y los temas de dashos-temas |
| **A2. Su nombre** | Nombre, versión e icono en la entrada, "Acerca de" y el instalador | No se lee "DashOS" en ninguna pantalla, salvo en "hecho con DashOS" | El dato del nombre, en DashOS |
| **A3. Sus programas** | Hangar y los nuestros en el disco, y la caja Amiga lista para usar | En un disco recién hecho, se abre un módulo en Chipnotik y una página en Tachyon sin instalar nada | F4 de DashOS; cada programa |
| **A4. Instalarla y ponerla al día** | Pendrive, clave propia, canales estable y pruebas | Se instala desde el pendrive y pasa sola de una versión a la siguiente | F1 y F2 de DashOS |
| **A5. Usarla a diario** | El usuario la usa una semana en un PC de verdad en vez de Linux | La lista de lo que le ha hecho volver a Linux está vacía o decidida | El PC de verdad, de dashos-base |
| **A6. Anunciarla** | Web, dominios y marca | Lo dice el usuario | Lo de abajo |

Para A1, dicho por dashos-temas: Zafiro se pone con `accent = sapphire` y `mode = light` en `Desktop/appearance`, y su fondo aparte, con
`zafiro.png` en `Desktop/wallpaper`. La clave no cambiará. El Zafiro con relieve está en su rama y todavía no ha entrado en DashOS.

Primero, el PC. La Raspberry Pi 5 va detrás: su lista de servicios sigue dentro del kernel de DashOS, y hasta que salga no se puede hacer una
receta para ella. En cuanto salga, `recipes/aliadaos-pi.toml` con la misma carpeta `disk/`.

## Antes de anunciarla

- Registrar aliadaos.com, aliadaos.org y aliada-os.com, y la marca en la EUIPO (clase 9, y la 42 si hay servicios). Lo hace el usuario.
- La palabra "Amiga" no va en la marca ni en el nombre de los temas: es de otros.
- Hasta que el usuario lo diga, ni el nombre, ni el logo, ni "cápsulas" salen al público.

## Lo que puede salir mal

| Riesgo | Qué se hace |
|---|---|
| DashOS cambia y la receta se rompe | `dashos.commit` fija la versión. Se sube a mano, tras volver a componer |
| Se acaba copiando DashOS aquí | Regla: aquí no hay código del sistema |
| Los ajustes de serie nuevos no llegan a quien ya la tiene instalada | Pasa hoy: las actualizaciones no tocan `Prefs`. Va en la propuesta del disco |
| Parece una copia de AmigaOS | Dibujos y nombres propios, como en los temas |

## Decidido por el usuario (2027-01-01)

1. **La marca se queda también en el repositorio de DashOS.** No se quita.
2. **El dibujo del logo no cambia**: es el de `docs/marca`, aprobado el 2026-11-19.
3. **El tema de serie es Zafiro.** Se hacen también los otros del Amiga, y el que más interesa es el de Magic WB. Los hace dashos-temas, en DashOS.
4. **El color del logo es el coral**, `#EE6A4D`. Para fondos oscuros o azules, `docs/marca/logo-oscuro.svg`.
