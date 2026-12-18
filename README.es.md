# ara1978 · Tropical Fruit Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Ventanas de maduración y preparación para doce frutas tropicales.**

## Qué hace

Un atlas de doce frutas tropicales: dados fruta, etapa de maduración (1 dura a 5 muy madura), cantidad y almacenamiento, estima días hasta estar lista, cuánto dura una vez madura, gramos comestibles tras pelar y quitar semillas, notas de preparación y cautelas específicas (daño por frío, carambola y riñones, bromelina de la piña, savia del mango).

## Demo (determinista, sin conexión)

```bash
./bin/ara1978 demo
./bin/ara1978 atlas exemplo/fruit.json
```

```json
{
  "fruit": "mango",
  "ripeness_status": "almost_ready",
  "days_to_ready": 2,
  "keep_days": 3,
  "edible_g": 780,
  "prep": "prep_mango",
  "warnings": [
    "mango_sap"
  ]
}
```

![Captura](assets/print.png)

Gráfico generado por la propia herramienta (`./bin/ara1978 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1978 serve        # http://127.0.0.1:19780
./bin/ara1978 --version
make check
```

Luego abre la dirección impresa (solo 127.0.0.1). La interfaz es trilingüe: inglés por defecto, con selector PT/ES y preferencia guardada.

## API local

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1978","porta":19780}` |
| `GET /api/demo` | resultado determinista de la demo |
| `POST /api/atlas` | cálculo principal, cuerpo JSON como `exemplo/fruit.json` |

Todos los endpoints son JSON local; nada sale de tu máquina.

## Pruebas

```bash
make check
```

Las pruebas cubren los cálculos del núcleo, la validación, el determinismo del gráfico, la página trilingüe (mismas claves i18n en EN/PT/ES) y los tres README.

## Privacidad

Local-first: escucha solo en 127.0.0.1, cero dependencias, sin CDN, sin telemetría, sin red externa.

## Límites honestos

El tiempo de maduración es una estimación de cocina: la variedad, la madurez en cosecha y la temperatura ambiente lo cambian por días; juzga también por olor, tacto y color. La carambola puede ser peligrosa para personas con enfermedad renal (e interactúa con algunos medicamentos): evítala en ese caso. La bromelina de la piña puede picar en la boca y ablandar; la savia de la piel del mango irrita a algunas personas. Desecha fruta con moho u olor fermentado. No es consejo médico.

## Licencia

MIT © 2026 allyxzs.
