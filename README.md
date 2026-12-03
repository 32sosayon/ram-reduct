# RAM Reduct

Monitor seguro de memoria para Linux, Windows y Android.

## Qué hace

- Muestra RAM, swap y presión de memoria.
- Identifica los procesos que más memoria consumen.
- Emite alertas antes de llegar al 90%.
- Puede ejecutarse como servicio de usuario en Linux.
- En Windows funciona con Python y `psutil`.
- Android muestra el estado de memoria usando las APIs oficiales.

No mata procesos, no borra cachés de aplicaciones y no promete liberar RAM
mágicamente. Linux usa memoria libre como caché; el objetivo es evitar presión,
swap excesivo y procesos descontrolados.

## Linux / Windows

```bash
python3 -m venv .venv
. .venv/bin/activate       # Linux
# .venv\Scripts\activate   # Windows
pip install -r requirements.txt
python ram_reduct.py --watch
```

Opciones:

```bash
python ram_reduct.py --once
python ram_reduct.py --watch --threshold 85
```

Para instalar el servicio Linux:

```bash
mkdir -p ~/.config/systemd/user
cp packaging/ram-reduct.service ~/.config/systemd/user/
systemctl --user daemon-reload
systemctl --user enable --now ram-reduct.service
```

## Android

`android/` contiene una app Kotlin mínima de solo lectura. Android limita
intencionadamente que una app cierre o limpie la memoria de otras aplicaciones.

## Seguridad

El modo automático solo registra alertas. Cualquier acción que requiera root,
como cambiar swap o liberar page cache, debe ser explícita y separada.
