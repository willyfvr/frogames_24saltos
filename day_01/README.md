# El recuento de la charca

Faltan 24 días para la Gran Fiesta del Nenúfar y la Rana Jefa te ha nombrado ayudante de organización. Tu primer encargo suena fácil: saber cuántas ranas caben en la fiesta. «Mira cuántas hubo a la vez ayer en el estanque, y con eso pedimos nenúfares», te dice, y te pasa la libreta del portero.

El portero es un tritón muy serio que apunta cada entrada y cada salida con su hora, una por línea y en orden: 07:42 R13 entra quiere decir que la rana R13 se metió en el agua a las 07:42. El estanque abre a las 00:00 vacío y ninguna rana entra dos veces sin haber salido antes.

Hay una pega: el tritón solo apunta la hora y el minuto, y cuando en un mismo minuto unas ranas salen y otras entran, las escribe en el orden que le da la gana. La norma de la charca es que en un mismo minuto, primero salen las que salen y después entran las que entran. Así que una rana que sale y otra que entra a la misma hora nunca han coincidido.

Por ejemplo:

```
07:42 R13 entra
07:45 R7 entra
07:51 R2 entra
07:58 R5 entra
07:58 R13 sale
08:03 R13 entra
08:03 R7 sale
08:10 R2 sale
```

- A las 07:42 entra R13: hay 1 rana. A las 07:45 entra R7: 2. A las 07:51 entra R2: 3.
- A las 07:58 la libreta pone primero que entra R5, pero en ese minuto también sale R13, y las salidas van antes: sale R13 (quedan 2) y entra R5 (vuelven a ser 3). Si contaras en el orden escrito, te saldrían 4 por un momento, y no es verdad.
- A las 08:03 sale R7 (2) y R13 vuelve a entrar (3).
- A las 08:10 sale R2: quedan 2.
  
En este ejemplo, el máximo de ranas a la vez en el estanque es **3**.

Tu input es la libreta completa de ayer. **¿Cuántas ranas hubo, como máximo, a la vez en el estanque?**

[Link to challenge](https://saltos.frogamesformacion.com/#/reto/1)