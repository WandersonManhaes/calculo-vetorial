# Aula 1 – Vetores e produto escalar

**Conteúdo:** vetores no plano e no espaço, comprimento, produto escalar, ângulo, desigualdade de Cauchy-Schwarz, projeção ortogonal e trabalho.

## Objetivos

Ao final desta aula, você deve ser capaz de:

- operar com vetores por componentes e interpretar o resultado no desenho;
- calcular comprimentos, versores e ângulos;
- demonstrar e usar a relação entre o produto escalar e o cosseno;
- decompor um vetor em uma parte paralela e outra perpendicular a uma direção;
- usar a projeção para calcular distâncias e trabalho.

**Por que isso importa.** O cálculo vetorial estuda grandezas que têm direção: vento, corrente do mar, campo elétrico, fluxo de calor. Quase todas as integrais do curso têm a mesma pergunta por trás: *quanto deste vetor aponta naquela direção?* Quem responde é o produto escalar.

## 1. O que é um vetor

Um **vetor** é um deslocamento: diz quanto andar e para onde, mas não de onde partir. Se $`P=(p_1,p_2,p_3)`$ e $`Q=(q_1,q_2,q_3)`$, o vetor que leva $`P`$ a $`Q`$ é

```math
\overrightarrow{PQ}=Q-P=(q_1-p_1,\;q_2-p_2,\;q_3-p_3).
```

**Fim menos início.** Deslocamentos iguais a partir de pontos diferentes são o **mesmo** vetor. Por isso, as componentes de $`\vec v=(v_1,v_2,v_3)`$ não são a posição de um ponto, e sim os passos em cada eixo.

Um número, sem direção, é chamado de **escalar**.

### Operações

```math
\vec u+\vec v=(u_1+v_1,\;u_2+v_2,\;u_3+v_3),\qquad c\,\vec v=(cv_1,\;cv_2,\;cv_3).
```

- **Soma:** faça o deslocamento $`\vec u`$ e, de onde parou, o deslocamento $`\vec v`$. A ordem não importa, e os dois caminhos formam um paralelogramo.
- **Múltiplo:** $`c\,\vec v`$ estica ou encolhe $`\vec v`$. Se $`c<0`$, inverte o sentido.
- **Diferença:** $`\vec u-\vec v`$ é o vetor que somado a $`\vec v`$ dá $`\vec u`$. Desenhados do mesmo ponto, ele sai da ponta de $`\vec v`$ e chega à ponta de $`\vec u`$.

Dois vetores não nulos são **paralelos** quando um é múltiplo do outro.

![Soma e diferença de vetores no paralelogramo](figura-1.png)

Os vetores $`\vec i=(1,0,0)`$, $`\vec j=(0,1,0)`$ e $`\vec k=(0,0,1)`$ formam a **base canônica**, e $`\vec v=v_1\vec i+v_2\vec j+v_3\vec k`$. As duas escritas dizem o mesmo.

No plano, basta retirar a terceira componente. Quase tudo nesta aula vale com qualquer número $`n`$ de componentes.

## 2. Comprimento

O **comprimento** (ou módulo, ou norma) de $`\vec v`$ é

```math
|\vec v|=\sqrt{v_1^2+v_2^2+v_3^2}.
```

É Pitágoras aplicado duas vezes: a diagonal do chão mede $`\sqrt{v_1^2+v_2^2}`$ e forma com a altura $`v_3`$ outro triângulo retângulo.

Da definição, $`|c\,\vec v|=|c|\,|\vec v|`$, porque $`\sqrt{c^2}=|c|`$.

Um **versor** é um vetor de comprimento 1. Para obter o versor de $`\vec v\ne\vec0`$, divida pelo comprimento:

```math
\hat v=\frac{\vec v}{|\vec v|},\qquad\text{e então}\qquad \vec v=|\vec v|\,\hat v.
```

Todo vetor não nulo se separa assim em **tamanho** vezes **direção**. Essa separação será usada em quase todas as aulas.

## 3. Produto escalar

### Definição

```math
\vec u\cdot\vec v=u_1v_1+u_2v_2+u_3v_3.
```

O resultado é um **número**, e não um vetor. Das contas com números, seguem:

- $`\vec u\cdot\vec v=\vec v\cdot\vec u`$;
- $`\vec u\cdot(\vec v+\vec w)=\vec u\cdot\vec v+\vec u\cdot\vec w`$;
- $`(c\,\vec u)\cdot\vec v=c\,(\vec u\cdot\vec v)`$;
- $`\vec v\cdot\vec v=|\vec v|^2`$.

As três primeiras dizem que podemos expandir produtos como em álgebra. Por exemplo,

```math
|\vec u-\vec v|^2=(\vec u-\vec v)\cdot(\vec u-\vec v)=|\vec u|^2-2\,\vec u\cdot\vec v+|\vec v|^2. \qquad (1)
```

A definição é fácil de calcular, mas não diz o que o número significa. O próximo teorema diz.

### Teorema 1 (significado geométrico)

*Se $`\theta`$ é o ângulo entre os vetores não nulos $`\vec u`$ e $`\vec v`$, com $`0\le\theta\le\pi`$, então*

```math
\vec u\cdot\vec v=|\vec u|\,|\vec v|\cos\theta.
```

**Demonstração.** Desenhe $`\vec u`$ e $`\vec v`$ do mesmo ponto. O terceiro lado do triângulo é $`\vec u-\vec v`$. Pela lei dos cossenos,

```math
|\vec u-\vec v|^2=|\vec u|^2+|\vec v|^2-2\,|\vec u|\,|\vec v|\cos\theta.
```

Pela igualdade (1), o mesmo lado ao quadrado é $`|\vec u|^2+|\vec v|^2-2\,\vec u\cdot\vec v`$. Comparando, sobra a igualdade do enunciado. Se os vetores são paralelos, não há triângulo: nesse caso, $`\vec u=c\,\vec v`$ e $`\vec u\cdot\vec v=c\,|\vec v|^2`$, que é $`|\vec u|\,|\vec v|`$ se $`c>0`$ e $`-|\vec u|\,|\vec v|`$ se $`c<0`$. $`\blacksquare`$

**O que ganhamos.** De um lado, uma conta com coordenadas. Do outro, geometria. O teorema permite passar de um para o outro:

```math
\cos\theta=\frac{\vec u\cdot\vec v}{|\vec u|\,|\vec v|}.
```

### O sinal

Como $`|\vec u|`$ e $`|\vec v|`$ são positivos, o sinal do produto é o do cosseno:

| $`\vec u\cdot\vec v`$ | Ângulo | Leitura |
|---|---|---|
| positivo | agudo | os vetores apontam mais ou menos para o mesmo lado |
| zero | reto | os vetores são perpendiculares |
| negativo | obtuso | apontam para lados opostos |

![O sinal do produto escalar](figura-2.png)

Dizemos que $`\vec u`$ e $`\vec v`$ são **ortogonais** quando $`\vec u\cdot\vec v=0`$. Com essa definição, o vetor nulo é ortogonal a todos.

## 4. Duas desigualdades

### Teorema 2 (Cauchy-Schwarz)

*Para quaisquer vetores, $`|\vec u\cdot\vec v|\le|\vec u|\,|\vec v|`$. A igualdade ocorre só quando um deles é múltiplo do outro.*

Pelo Teorema 1, isso é $`|\cos\theta|\le1`$. Mas há uma demonstração sem desenho, que vale para vetores com qualquer número de componentes, onde não sabemos ainda o que é "ângulo".

**Demonstração.** Se $`\vec v=\vec0`$, os dois lados são zero. Se $`\vec v\ne\vec0`$, considere, para cada número $`t`$,

```math
p(t)=|\vec u-t\,\vec v|^2=|\vec v|^2t^2-2(\vec u\cdot\vec v)\,t+|\vec u|^2.
```

É um polinômio do 2º grau que nunca é negativo, pois é um quadrado de comprimento. Logo, seu discriminante não é positivo: $`4(\vec u\cdot\vec v)^2-4|\vec u|^2|\vec v|^2\le0`$, que é a desigualdade. Há igualdade quando $`p`$ tem raiz, isto é, quando $`\vec u=t\,\vec v`$ para algum $`t`$. $`\blacksquare`$

Com $`n`$ componentes, a fórmula do cosseno passa a ser a **definição** de ângulo. O Teorema 2 garante que a fração fica entre $`-1`$ e $`1`$, e a definição faz sentido.

### Corolário (desigualdade triangular)

```math
|\vec u+\vec v|\le|\vec u|+|\vec v|.
```

**Demonstração.** $`|\vec u+\vec v|^2=|\vec u|^2+2\,\vec u\cdot\vec v+|\vec v|^2\le|\vec u|^2+2|\vec u||\vec v|+|\vec v|^2=(|\vec u|+|\vec v|)^2`$. Basta extrair a raiz. $`\blacksquare`$

É o fato conhecido de que ir direto nunca é mais longo do que passar por outro ponto.

## 5. Projeção ortogonal

A pergunta central: **quanto de $`\vec u`$ aponta na direção de $`\vec v`$?** Imagine raios de luz perpendiculares à reta de $`\vec v`$: a sombra de $`\vec u`$ nessa reta é a projeção.

### Definição

Seja $`\vec v\ne\vec0`$.

- A **componente** de $`\vec u`$ na direção de $`\vec v`$ é o número $`\vec u\cdot\hat v=|\vec u|\cos\theta`$. Pode ser negativo.
- A **projeção** de $`\vec u`$ sobre $`\vec v`$ é o vetor

```math
\mathrm{proj}_{\vec v}\,\vec u=(\vec u\cdot\hat v)\,\hat v=\frac{\vec u\cdot\vec v}{\vec v\cdot\vec v}\,\vec v.
```

A última forma evita raízes quadradas e é a melhor para contas à mão.

### Teorema 3

*Seja $`\vec p=\mathrm{proj}_{\vec v}\,\vec u`$ e $`\vec n=\vec u-\vec p`$. Então:*

*(a) $`\vec u=\vec p+\vec n`$, com $`\vec p`$ paralelo e $`\vec n`$ ortogonal a $`\vec v`$, e essa decomposição é única;*

*(b) entre todos os múltiplos de $`\vec v`$, $`\vec p`$ é o mais próximo de $`\vec u`$.*

**Demonstração.** (a) Procuramos $`t`$ tal que $`\vec u-t\,\vec v`$ seja ortogonal a $`\vec v`$: $`(\vec u-t\,\vec v)\cdot\vec v=0`$, ou $`\vec u\cdot\vec v=t\,|\vec v|^2`$. Há uma única solução, $`t=\frac{\vec u\cdot\vec v}{|\vec v|^2}`$, e ela dá $`\vec p`$.

(b) Seja $`s\,\vec v`$ outro múltiplo. Escreva $`\vec u-s\,\vec v=\vec n+(\vec p-s\,\vec v)`$. Os dois termos são ortogonais, pois o segundo é múltiplo de $`\vec v`$. Ao expandir o quadrado, o termo do meio some:

```math
|\vec u-s\,\vec v|^2=|\vec n|^2+|\vec p-s\,\vec v|^2\ge|\vec n|^2.
```

A igualdade ocorre só em $`s\,\vec v=\vec p`$. $`\blacksquare`$

A parte (b) dá um método para a distância de um ponto a uma reta: ela é $`|\vec n|`$ (Exemplo 8). A mesma ideia, em outra roupa, está no ajuste por mínimos quadrados.

![Projeção: a sombra e a menor distância](figura-3.png)

## 6. Trabalho

Uma força constante $`\vec F`$ age sobre um corpo que se desloca de $`A`$ a $`B`$ em linha reta. Só a parte da força **na direção do movimento** realiza trabalho. Ele é essa componente vezes a distância:

```math
W=(|\vec F|\cos\theta)\,|\overrightarrow{AB}|=\vec F\cdot\overrightarrow{AB}.
```

Uma força perpendicular ao movimento não realiza trabalho, e uma força contrária realiza trabalho negativo. Na Aula 7, a força vai variar e o caminho será curvo. Dividiremos o caminho em pedacinhos quase retos e somaremos produtos como este: será a **integral de linha**.

## 7. Exemplos resolvidos

**Exemplo 1 (deslocamento e versor).** Dados $`P=(1,2,0)`$ e $`Q=(3,-1,6)`$, calcule $`\overrightarrow{PQ}`$, seu comprimento e seu versor.

$`\overrightarrow{PQ}=(2,-3,6)`$ e $`|\overrightarrow{PQ}|=\sqrt{4+9+36}=7`$. O versor é $`\left(\frac27,-\frac37,\frac67\right)`$.

**Exemplo 2 (travessia de um rio).** Um barco faz 4 m/s em relação à água. O rio tem 60 m de largura e corrente de 3 m/s. (a) Se o barco aponta para a margem oposta, onde ele chega? (b) Para onde deve apontar para atravessar em linha reta?

Sejam $`x`$ a direção da corrente e $`y`$ a da travessia.

(a) A velocidade é $`(0,4)+(3,0)=(3,4)`$, de módulo 5 m/s. A travessia depende só da componente $`y`$: $`\frac{60}4=15`$ s. Nesse tempo, a corrente leva o barco $`3\cdot15=45`$ m rio abaixo.

(b) A componente $`x`$ da velocidade do barco deve ser $`-3`$, para anular a corrente. Como o módulo é 4, a outra é $`\sqrt{16-9}=\sqrt7\approx2{,}65`$ m/s. A travessia leva $`\frac{60}{\sqrt7}\approx22{,}7`$ s: é mais curta e mais demorada.

![A travessia nos dois casos](figura-4.png)

**Exemplo 3 (ângulo).** Calcule o ângulo entre $`\vec u=(1,1,0)`$ e $`\vec v=(0,1,1)`$.

$`\cos\theta=\frac{0+1+0}{\sqrt2\cdot\sqrt2}=\frac12`$, e $`\theta=60^\circ`$. São as diagonais de duas faces vizinhas de um cubo. Faz sentido: as diagonais das três faces que se tocam formam um triângulo equilátero.

**Exemplo 4 (triângulo retângulo).** Mostre que o triângulo de vértices $`A=(2,1,0)`$, $`B=(4,2,2)`$ e $`C=(3,-1,0)`$ é retângulo e calcule a área.

$`\overrightarrow{AB}=(2,1,2)`$ e $`\overrightarrow{AC}=(1,-2,0)`$. O produto é $`2-2+0=0`$: o ângulo em $`A`$ é reto. A área é $`\frac12\cdot3\cdot\sqrt5=\frac{3\sqrt5}2`$.

**Exemplo 5 (decomposição).** Decomponha $`\vec u=(5,1,2)`$ em uma parte paralela e outra ortogonal a $`\vec v=(2,1,2)`$.

$`\frac{\vec u\cdot\vec v}{\vec v\cdot\vec v}=\frac{10+1+4}{4+1+4}=\frac53`$. Assim, $`\vec p=\left(\frac{10}3,\frac53,\frac{10}3\right)`$ e $`\vec n=\vec u-\vec p=\left(\frac53,-\frac23,-\frac43\right)`$.

Confira sempre: $`\vec n\cdot\vec v=\frac{10}3-\frac23-\frac83=0`$.

**Exemplo 6 (plano inclinado).** Um bloco de peso 100 N está em uma rampa de $`30^\circ`$. Que parte do peso puxa o bloco rampa abaixo?

O peso é $`\vec P=(0,-100)`$, e a direção da descida é $`\hat d=(\cos30^\circ,-\mathrm{sen}\,30^\circ)`$. A componente é $`\vec P\cdot\hat d=100\cdot\frac12=50`$ N. A outra parte, que aperta o bloco contra a rampa, mede $`\sqrt{100^2-50^2}=50\sqrt3\approx86{,}6`$ N.

**Exemplo 7 (trabalho).** A força $`\vec F=(6,2,-1)`$ N desloca um corpo de $`A=(0,0,0)`$ a $`B=(3,4,2)`$, em metros. Calcule o trabalho. E se o corpo passar antes por $`C=(3,0,0)`$?

$`W=18+8-2=24`$ J. Passando por $`C`$: $`\vec F\cdot(3,0,0)+\vec F\cdot(0,4,2)=18+6=24`$ J. É igual, porque $`\vec F\cdot\overrightarrow{AC}+\vec F\cdot\overrightarrow{CB}=\vec F\cdot(\overrightarrow{AC}+\overrightarrow{CB})=\vec F\cdot\overrightarrow{AB}`$. Para uma força **constante**, o caminho não importa. Na Aula 8, veremos para quais forças variáveis isso continua valendo.

**Exemplo 8 (distância de ponto a reta).** Calcule a distância de $`P=(4,3,1)`$ à reta que passa por $`A=(1,0,1)`$ com a direção de $`\vec v=(1,2,2)`$, e o ponto da reta mais próximo de $`P`$.

$`\overrightarrow{AP}=(3,3,0)`$. A projeção sobre $`\vec v`$ é $`\frac{3+6+0}9\,\vec v=(1,2,2)`$. A parte ortogonal é $`\vec n=(2,1,-2)`$, de comprimento 3. A distância é 3, e o ponto é $`A+(1,2,2)=(2,2,3)`$.

**Exemplo 9 (geometria sem coordenadas).** Prove que todo ângulo inscrito em uma semicircunferência é reto.

Seja $`O`$ o centro, $`AB`$ um diâmetro e $`P`$ outro ponto da circunferência. Chame $`\vec a=\overrightarrow{OA}`$ e $`\vec p=\overrightarrow{OP}`$. Então $`\overrightarrow{OB}=-\vec a`$, $`\overrightarrow{AP}=\vec p-\vec a`$ e $`\overrightarrow{BP}=\vec p+\vec a`$. Logo,

```math
\overrightarrow{AP}\cdot\overrightarrow{BP}=(\vec p-\vec a)\cdot(\vec p+\vec a)=|\vec p|^2-|\vec a|^2=0,
```

pois ambos são raios.

**Exemplo 10 (quatro dimensões).** Três pessoas deram notas de 0 a 5 a quatro filmes (dados fictícios): Ana $`(5,3,1,1)`$, Bia $`(4,3,0,1)`$ e Caio $`(1,1,5,4)`$. Com quem Ana se parece mais?

Com Bia, $`\cos\theta=\frac{20+9+0+1}{6\cdot\sqrt{26}}\approx0{,}981`$, ou cerca de $`11^\circ`$. Com Caio, $`\cos\theta=\frac{5+3+5+4}{6\cdot\sqrt{43}}\approx0{,}432`$, ou cerca de $`64^\circ`$. O gosto de Ana se parece mais com o de Bia. Essa **similaridade de cossenos** é usada em sistemas de recomendação e na comparação de textos.

## 8. Erros comuns

- **Tratar $`\vec u\cdot\vec v`$ como vetor.** É um número. Por isso, $`\vec u\cdot\vec v\cdot\vec w`$ não faz sentido.
- **Cancelar um vetor.** De $`\vec u\cdot\vec v=\vec u\cdot\vec w`$ segue só que $`\vec v-\vec w`$ é ortogonal a $`\vec u`$.
- **Somar comprimentos.** Em geral, $`|\vec u+\vec v|\ne|\vec u|+|\vec v|`$. No Exemplo 2, $`4`$ e $`3`$ dão $`5`$.
- **Trocar a ordem em $`\overrightarrow{PQ}`$.** É $`Q-P`$.
- **Projetar sobre o vetor errado.** Em $`\mathrm{proj}_{\vec v}\,\vec u`$, o resultado é múltiplo de $`\vec v`$, e quem se divide é $`\vec v\cdot\vec v`$.
- **Esquecer o quadrado.** $`\frac{\vec u\cdot\vec v}{|\vec v|}`$ é a componente (número). $`\frac{\vec u\cdot\vec v}{|\vec v|^2}`$ é o fator que multiplica $`\vec v`$.

## 9. Resumo

- $`\overrightarrow{PQ}=Q-P`$, e $`\vec v=|\vec v|\,\hat v`$: tamanho vezes direção.
- $`\vec u\cdot\vec v=u_1v_1+u_2v_2+u_3v_3=|\vec u|\,|\vec v|\cos\theta`$.
- $`\vec u\cdot\vec v=0`$ equivale a vetores ortogonais.
- $`|\vec u\cdot\vec v|\le|\vec u|\,|\vec v|`$ e $`|\vec u+\vec v|\le|\vec u|+|\vec v|`$.
- $`\mathrm{proj}_{\vec v}\,\vec u=\frac{\vec u\cdot\vec v}{\vec v\cdot\vec v}\,\vec v`$, o múltiplo de $`\vec v`$ mais próximo de $`\vec u`$.
- Trabalho de força constante: $`W=\vec F\cdot\overrightarrow{AB}`$.

## Questões

**Nível 1: conceitos**

1. Classifique como verdadeira ou falsa e justifique:  
   (a) se $`\vec u\cdot\vec v=0`$, um dos vetores é nulo;  
   (b) se $`|\vec u+\vec v|=|\vec u|+|\vec v|`$, com vetores não nulos, então eles têm a mesma direção e o mesmo sentido;  
   (c) $`(\vec u\cdot\vec v)\,\vec w=\vec u\,(\vec v\cdot\vec w)`$ sempre;  
   (d) a projeção de $`\vec u`$ sobre $`\vec v`$ não muda se $`\vec v`$ for trocado por $`-2\,\vec v`$;  
   (e) se $`|\vec u|=|\vec v|`$, então $`\vec u+\vec v`$ e $`\vec u-\vec v`$ são ortogonais.
2. Para $`\vec u=(2,-1,2)`$ e $`\vec v=(1,2,-2)`$, calcule $`3\vec u-2\vec v`$, $`|\vec u|`$, $`|\vec v|`$, $`\vec u\cdot\vec v`$ e o ângulo entre eles.
3. Para que valor de $`k`$ os vetores $`(k,2,-1)`$ e $`(3,k,10)`$ são ortogonais?
4. Sem calcular o ângulo, diga se é agudo, reto ou obtuso: (a) $`(1,2,3)`$ e $`(-3,1,0)`$; (b) $`(2,0,1)`$ e $`(1,5,-2)`$; (c) $`(1,1,1)`$ e $`(4,-1,0)`$.

**Nível 2: aplicação**

5. Em um cubo, calcule o ângulo entre uma diagonal do cubo e uma aresta que sai do mesmo vértice, e o ângulo agudo entre duas diagonais do cubo.
6. Decomponha $`\vec u=(7,0,-2)`$ em uma parte paralela e outra ortogonal a $`\vec v=(2,-1,-2)`$.
7. Calcule a distância de $`P=(3,1,4)`$ à reta que passa por $`A=(0,1,1)`$ com a direção de $`(2,-2,1)`$, e o ponto da reta mais próximo de $`P`$.
8. Uma pessoa puxa uma caixa por 12 m no chão horizontal, com força de 50 N que forma com o chão um ângulo de cosseno $`0{,}8`$. O atrito é de 15 N. Calcule o trabalho de cada força, inclusive do peso, e o total.
9. Um avião voa a 250 km/h em relação ao ar. O vento sopra para leste a 70 km/h, e o piloto quer ir para o norte. Em que direção deve apontar? Quanto tempo leva para percorrer 360 km?

**Nível 3: demonstração**

10. Prove a **lei do paralelogramo**, $`|\vec u+\vec v|^2+|\vec u-\vec v|^2=2|\vec u|^2+2|\vec v|^2`$, e a fórmula $`\vec u\cdot\vec v=\frac14\left(|\vec u+\vec v|^2-|\vec u-\vec v|^2\right)`$. Interprete a primeira em termos dos lados e das diagonais.
11. Prove que as três alturas de um triângulo se encontram em um ponto. *Sugestão:* seja $`H`$ o encontro das alturas de $`A`$ e de $`B`$, e use as posições $`\vec a,\vec b,\vec c,\vec h`$ dos quatro pontos.
12. Use Cauchy-Schwarz para provar que $`(x+y+z)\left(\frac1x+\frac1y+\frac1z\right)\ge9`$ para $`x,y,z>0`$. Quando há igualdade?

<details>
<summary><b>Gabarito comentado</b></summary>

1. (a) Falsa: $`(1,0,0)\cdot(0,1,0)=0`$. (b) Verdadeira: elevando ao quadrado, $`\vec u\cdot\vec v=|\vec u|\,|\vec v|`$, isto é, $`\cos\theta=1`$. (c) Falsa: o lado esquerdo é múltiplo de $`\vec w`$ e o direito, de $`\vec u`$. Com $`\vec u=\vec v=\vec i`$ e $`\vec w=\vec j`$, obtém-se $`\vec j`$ e $`\vec0`$. (d) Verdadeira: em $`\frac{\vec u\cdot\vec v}{\vec v\cdot\vec v}\,\vec v`$, o fator $`-2`$ aparece duas vezes em cima e duas embaixo. (e) Verdadeira: $`(\vec u+\vec v)\cdot(\vec u-\vec v)=|\vec u|^2-|\vec v|^2=0`$. São as diagonais de um losango.
2. $`3\vec u-2\vec v=(4,-7,10)`$; $`|\vec u|=|\vec v|=3`$; $`\vec u\cdot\vec v=2-2-4=-4`$; $`\cos\theta=-\frac49`$ e $`\theta\approx116{,}4^\circ`$.
3. $`3k+2k-10=0`$, e $`k=2`$.
4. (a) $`-1`$: obtuso. (b) $`0`$: reto. (c) $`3`$: agudo.
5. Com aresta 1: $`\cos\alpha=\frac{(1,1,1)\cdot(1,0,0)}{\sqrt3}=\frac1{\sqrt3}`$, e $`\alpha\approx54{,}7^\circ`$. Duas diagonais têm as direções de $`(1,1,1)`$ e $`(1,1,-1)`$: $`\cos\beta=\frac13`$, e $`\beta\approx70{,}5^\circ`$.
6. O fator é $`\frac{14+0+4}9=2`$: $`\vec p=(4,-2,-4)`$ e $`\vec n=(3,2,2)`$. Confere: $`\vec n\cdot\vec v=6-2-4=0`$.
7. $`\overrightarrow{AP}=(3,0,3)`$, e o fator é $`\frac{6+0+3}9=1`$. Assim, $`\vec p=(2,-2,1)`$, $`\vec n=(1,2,2)`$, a distância é 3 e o ponto é $`(2,-1,2)`$.
8. Quem puxa: $`50\cdot0{,}8\cdot12=480`$ J. Atrito, contrário ao movimento: $`-15\cdot12=-180`$ J. Peso, perpendicular ao movimento: 0. Total: 300 J.
9. A componente leste da velocidade do avião deve ser $`-70`$. A componente norte é $`\sqrt{250^2-70^2}=240`$ km/h. Ele aponta para o norte com um desvio para **oeste** de ângulo com seno $`\frac{70}{250}`$, cerca de $`16{,}3^\circ`$. O tempo é $`\frac{360}{240}=1{,}5`$ h.
10. $`|\vec u\pm\vec v|^2=|\vec u|^2\pm2\,\vec u\cdot\vec v+|\vec v|^2`$. Somando as duas, os termos do meio se cancelam, e sai a primeira. Subtraindo, sobra $`4\,\vec u\cdot\vec v`$, e sai a segunda. Em um paralelogramo, a soma dos quadrados das diagonais é a soma dos quadrados dos quatro lados. A segunda mostra que quem sabe medir comprimentos sabe calcular produtos escalares, e portanto ângulos.
11. Por hipótese, $`(\vec h-\vec a)\cdot(\vec c-\vec b)=0`$ e $`(\vec h-\vec b)\cdot(\vec a-\vec c)=0`$. Expandindo, vale sempre $`(\vec h-\vec a)\cdot(\vec c-\vec b)+(\vec h-\vec b)\cdot(\vec a-\vec c)+(\vec h-\vec c)\cdot(\vec b-\vec a)=0`$, porque cada produto aparece uma vez com cada sinal. Logo a terceira parcela também é zero: $`CH`$ é perpendicular a $`AB`$, e $`H`$ está na altura de $`C`$.
12. Tome $`\vec u=(\sqrt x,\sqrt y,\sqrt z)`$ e $`\vec v=\left(\frac1{\sqrt x},\frac1{\sqrt y},\frac1{\sqrt z}\right)`$. Então $`\vec u\cdot\vec v=3`$, e $`9=(\vec u\cdot\vec v)^2\le|\vec u|^2|\vec v|^2`$, que é o produto do enunciado. Há igualdade quando $`\vec u=t\,\vec v`$, ou $`x=y=z=t`$.

</details>

## No computador

[`aula01.py`](aula01.py) confere as contas dos exemplos e das questões e gera as figuras desta aula.

[Início](../README.md)
