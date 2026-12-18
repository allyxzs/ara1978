# ara1978 · Tropical Fruit Atlas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

**Janelas de maturação e preparo para doze frutas tropicais.**

## O que faz

Um atlas de doze frutas tropicais: dados fruta, estágio de maturação (1 dura a 5 muito madura), quantidade e armazenamento, estima dias até ficar pronta, quanto dura depois de madura, gramas comestíveis após descascar e tirar sementes, notas de preparo e cautelas específicas (dano por frio, carambola e rins, bromelina do abacaxi, seiva da manga).

## Demo (determinística, offline)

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

![Print](assets/print.png)

Gráfico gerado pela própria ferramenta (`./bin/ara1978 grafico assets/grafico.svg`):

![grafico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1978 serve        # http://127.0.0.1:19780
./bin/ara1978 --version
make check
```

Depois abra o endereço impresso (só 127.0.0.1). A interface é trilíngue: inglês padrão, com seletor PT/ES e preferência salva.

## API local

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1978","porta":19780}` |
| `GET /api/demo` | resultado determinístico da demo |
| `POST /api/atlas` | cálculo principal, corpo JSON como `exemplo/fruit.json` |

Todos os endpoints são JSON local; nada sai da sua máquina.

## Testes

```bash
make check
```

Os testes cobrem os cálculos do núcleo, validação, determinismo do gráfico, a página trilíngue (mesmas chaves i18n em EN/PT/ES) e os três READMEs.

## Privacidade

Local-first: escuta só em 127.0.0.1, zero dependências, sem CDN, sem telemetria, sem rede externa.

## Limites honestos

O tempo de maturação é estimativa de cozinha — variedade, maturidade na colheita e temperatura do ambiente mudam dias; julgue também por cheiro, maciez e cor. Carambola pode ser perigosa para quem tem doença renal (e interage com alguns remédios) — evite nesse caso. A bromelina do abacaxi pode arder a boca e amaciar; a seiva da casca da manga irrita algumas pessoas. Descarte fruta mofada ou com cheiro fermentado. Não é conselho médico.

## Licença

MIT © 2026 allyxzs.
