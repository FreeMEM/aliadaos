# Propuesta: el disco, en la receta

De aliadaos para dashos-paquetes, 2027-01-01. **Aceptada por dashos-paquetes el mismo día**, sin programar todavía: va detrás de la receta
mínima y de la de una sola ventana. Cuando esté, el texto bueno será el de `docs/referencia/recetas.md` en DashOS, y este fichero sobra.

Lo que añadió: las carpetas prohibidas se leen de `FUERA`, no de una copia; y lo de actualizar los ajustes de serie (al final) se decide en F1
con el usuario. Hasta entonces van en `Prefs/Env-Archive`, y ese sitio puede cambiar.

Hoy la receta dice qué arranca, y `tools/disco_archivos.py` decide qué va en `SYS:`, con variables `DASHOS_*`. Falta que también lo diga la
receta.

## Qué se escribe

Una tabla más, `[[files]]`, con las mismas reglas que `[[service]]` y `[[data]]`:

```toml
remove-files = ["Wallpapers/mar.png", "Prefs/Presets/"]   # de la receta de la que se parte; con / al final, el cajón entero

[[files]]
name = "aspecto"           # sin repetir
folder = "disk"            # una carpeta. Sin folder ni file, la que se llama como name
to = ""                    # dónde, desde la raíz de SYS:. Sin to, la raíz

[[files]]
name = "hangar"
file = "hangar"            # un fichero suelto: un programa compilado
to = "Programs/Hangar"
optional = true            # si no está, se sigue sin él
```

- Las carpetas y los ficheros se buscan al lado de la receta y después en los `--from`, como los programas.
- Los ajustes de serie son ficheros de `Prefs/Env-Archive` dentro de la carpeta, tal cual. La receta no tiene claves para ellos.
- **Mañana, paquetes**: `name` será el nombre del paquete. Si no hay carpeta ni fichero, se busca en el índice. La receta no cambia.

## En qué orden

1. Los ficheros de la receta de la que se parte.
2. Se quita lo de `remove-files`. Quitar algo que no está es un error, como con los servicios.
3. Los de esta receta, encima.

Un fichero que estaba se cambia entero: no se mezclan ajustes línea a línea. `componer.py` dice cuáles ha cambiado. Dos `[[files]]` de la
misma receta con el mismo fichero son un error.

## Qué no se deja

- **Nada en `State`, `Packages`, `Users`, `Home`, `Work` ni `Amiga`**: son de la máquina y de la gente. Es la lista `FUERA` de
  `paq/src/sistema.rs`, menos `Prefs`.
- **Ni enlaces, ni `..`, ni dos nombres que solo cambien en mayúsculas**: en DashOS son el mismo fichero.
- **Dueño y permisos no se dicen**: los pone la herramienta, como hoy, y son los mismos para todas las recetas. Así nadie se da permisos desde
  una carpeta.
- **El AmigaOS de quien compila no entra en la receta.** Es suyo y no se reparte. Sigue como opción de la orden que hace el disco en casa.

## Qué sale

`componer.py receta --disk CARPETA` deja el árbol de `SYS:` montado. De ahí siguen los de ahora: `disco_archivos.py` hace el disco y
`imagen_sys.py` la imagen firmada. Con eso, el disco de usar de hoy es un caso más:

| Hoy | En la receta |
|---|---|
| Fondos y fondos retro | `[[files]]` con la carpeta donde los deja su generador |
| `build/Locale` | `[[files]]` con `to = "Locale"` |
| Hangar y los programas del disco | `[[files]]` con `file` |
| `DASHOS_PREFS`, el dock y el fondo de serie | Ficheros de `Prefs/Env-Archive/Desktop` |
| `DASHOS_DISCO=uso` y la lista `USO_FUERA` | La receta de pruebas parte de la de usar y añade su carpeta |

## Cómo se sabe que está bien

1. El árbol de la receta `pc.toml` es igual, fichero a fichero, que el que hace hoy `disco_archivos.py` con `DASHOS_DISCO=uso`.
2. Una receta que parte de ella con una carpeta de dos ficheros se diferencia solo en esos dos.
3. Cada cosa de "Qué no se deja" da su error, con su prueba.

## Lo que no sé resolver y hay que hablar

**Los ajustes de serie no se actualizan.** `Prefs` está en `FUERA`: la imagen del sistema no lo cubre. Si la versión 2 de una distribución
cambia su dock o su tema de serie, solo lo verá quien la instale de nuevo. Y no vale con cubrir `Prefs` entero, porque ahí están también la red
y la zona horaria de la máquina. Una salida: que lo de fábrica viva en un cajón que sí cubra la imagen, y que `SYS:Prefs/Env-Archive` quede
para lo que cambie el administrador. El orden al entrar sería: la persona, la máquina, la fábrica. No corre prisa hasta F1, pero cambia dónde
pone sus ficheros cada distribución.
