# Estrutura de Programas

{{quote {author: "_why", title: "Why's (Poignant) Guide to Ruby", chapter: true}

E meu coração brilha em vermelho vivo sob minha pele fina e translúcida e eles precisam administrar 10cc de JavaScript para me trazer de volta. (Eu respondo bem a toxinas no sangue.) Cara, esse negócio vai chutar os pêssegos direto para fora das suas guelras!

quote}}

{{index why, "Poignant Guide"}}

{{figure {url: "img/chapter_picture_2.jpg", alt: "Ilustração mostrando vários tentáculos segurando peças de xadrez", chapter: framed}}}

Neste capítulo, começaremos a fazer coisas que podem realmente ser chamadas de _programação_. Vamos expandir nosso domínio da linguagem JavaScript além dos substantivos e fragmentos de frases que vimos até agora, até o ponto em que possamos expressar uma prosa significativa.

## Expressões e instruções

{{index grammar, [syntax, expression], [code, "structure of"], grammar, [JavaScript, syntax]}}

No [Capítulo ?](values), criamos valores e aplicamos operadores a eles para obter novos valores. Criar valores dessa forma é a principal substância de qualquer programa JavaScript. Mas essa substância precisa ser estruturada em algo maior para ser útil. É isso que veremos neste capítulo.

{{index "literal expression", [parentheses, expression]}}

Um fragmento de código que produz um valor é chamado de _((expressão))_. Todo valor que é escrito literalmente (como `22` ou `"psychoanalysis"`) é uma expressão. Uma expressão entre parênteses também é uma expressão, assim como um ((operador binário)) aplicado a duas expressões ou um ((operador unário)) aplicado a uma.

{{index [nesting, "of expressions"], "human language"}}

Isso mostra parte da beleza de uma interface baseada em linguagem. Expressões podem conter outras expressões de maneira semelhante a como orações subordinadas em linguagens humanas são aninhadas—uma oração pode conter suas próprias suborações, e assim por diante. Isso nos permite construir expressões que descrevem cálculos arbitrariamente complexos.

{{index statement, semicolon, program}}

Se uma expressão corresponde a um fragmento de frase, uma _instrução_ JavaScript corresponde a uma frase completa. Um programa é uma lista de instruções.

{{index [syntax, statement]}}

O tipo mais simples de instrução é uma expressão seguida de ponto e vírgula. Este é um programa:

```
1;
!false;
```

No entanto, é um programa inútil. Uma ((expressão)) pode simplesmente produzir um valor, que então pode ser usado pelo código que a envolve. Porém, uma ((instrução)) existe por si só, então, se não afeta o mundo, é inútil. Ela pode exibir algo na tela, como com `console.log`, ou alterar o estado da máquina de uma forma que afete as instruções que vêm depois. Essas mudanças são chamadas de _((efeitos colaterais))_. As instruções no exemplo anterior apenas produzem os valores `1` e `true` e então os descartam imediatamente. Isso não deixa nenhuma marca no mundo. Quando você executa esse programa, nada observável acontece.

{{index "programming style", "automatic semicolon insertion", semicolon}}

Em alguns casos, o JavaScript permite omitir o ponto e vírgula no final de uma instrução. Em outros casos, ele precisa estar presente, ou a próxima ((linha)) será tratada como parte da mesma instrução. As regras sobre quando ele pode ser omitido com segurança são um pouco complexas e propensas a erro. Portanto, neste livro, toda instrução que precisar de ponto e vírgula sempre terá um. Recomendo que você faça o mesmo, pelo menos até aprender mais sobre as sutilezas da ausência de ponto e vírgula.

## Ligações

{{indexsee variable, binding}}
{{index [syntax, statement], [binding, definition], "side effect", [memory, organization], [state, in binding]}}

Como um programa mantém um estado interno? Como ele lembra das coisas? Vimos como produzir novos valores a partir de valores antigos, mas isso não altera os valores antigos, e o novo valor precisa ser usado imediatamente ou desaparecerá novamente. Para capturar e manter valores, o JavaScript fornece algo chamado _ligação_, ou _variável_.

```
let caught = 5 * 5;
```

{{index "let keyword"}}

Isso nos dá um segundo tipo de ((instrução)). A palavra especial (_((palavra-chave))_) `let` indica que essa instrução vai definir uma ligação. Ela é seguida pelo nome da ligação e, se quisermos atribuir imediatamente um valor a ela, por um operador `=` e uma expressão.

O exemplo cria uma ligação chamada `caught` e a usa para capturar o número produzido pela multiplicação de 5 por 5.

Depois que uma ligação é definida, seu nome pode ser usado como uma ((expressão)). O valor dessa expressão é o valor que a ligação contém no momento. Veja um exemplo:

```
let ten = 10;
console.log(ten * ten);
// → 100
```

{{index "= operator", assignment, [binding, assignment]}}

Quando uma ligação aponta para um valor, isso não significa que ela está presa a esse valor para sempre. O operador `=` pode ser usado a qualquer momento em ligações existentes para desconectá-las de seu valor atual e fazê-las apontar para um novo:

```
let mood = "light";
console.log(mood);
// → light
mood = "dark";
console.log(mood);
// → dark
```

{{index [binding, "model of"], "tentacle (analogy)"}}

Você deve imaginar ligações como tentáculos, e não como caixas. Elas não _contêm_ valores; elas os _seguram_—duas ligações podem se referir ao mesmo valor. Um programa só pode acessar os valores aos quais ainda tem uma referência. Quando você precisa lembrar de algo, você cresce um tentáculo para segurá-lo ou reconecta um dos seus tentáculos existentes a ele.

Vamos ver outro exemplo. Para lembrar quantos dólares Luigi ainda lhe deve, você cria uma ligação. Quando ele paga $35, você dá a essa ligação um novo valor.

```
let luigisDebt = 140;
luigisDebt = luigisDebt - 35;
console.log(luigisDebt);
// → 105
```

{{index undefined}}

Quando você define uma ligação sem atribuir um valor a ela, o tentáculo não tem nada para segurar, então termina no ar. Se você pedir o valor de uma ligação vazia, receberá o valor `undefined`.

{{index "let keyword"}}

Uma única instrução `let` pode definir múltiplas ligações. As definições devem ser separadas por vírgulas:

```
let one = 1, two = 2;
console.log(one + two);
// → 3
```

As palavras `var` e `const` também podem ser usadas para criar ligações, de forma semelhante a `let`.

```
var name = "Ayda";
const greeting = "Hello ";
console.log(greeting + name);
// → Hello Ayda
```

{{index "var keyword"}}

A primeira delas, `var` (abreviação de "variable"), era a forma de declarar ligações no JavaScript antes de 2015, quando `let` ainda não existia. Voltarei à forma exata como ela difere de `let` no [próximo capítulo](functions). Por enquanto, lembre-se de que ela faz basicamente a mesma coisa, mas raramente a usaremos neste livro porque se comporta de maneira estranha em algumas situações.

{{index "const keyword", naming}}

A palavra `const` significa _((constante))_. Ela define uma ligação constante, que aponta para o mesmo valor enquanto existir. Isso é útil para ligações que apenas dão um nome a um valor para que você possa se referir a ele facilmente depois.

## Nomes de ligações

{{index "underscore character", "dollar sign", [binding, naming]}}

Nomes de ligações podem ser qualquer sequência de uma ou mais letras. Dígitos podem fazer parte dos nomes—`catch22` é um nome válido, por exemplo—mas o nome não deve começar com um dígito. Um nome de ligação pode incluir cifrões (`$`) ou sublinhados (`_`), mas nenhum outro sinal de pontuação ou caractere especial.

{{index [syntax, identifier], "implements (reserved word)", "interface (reserved word)", "package (reserved word)", "private (reserved word)", "protected (reserved word)", "public (reserved word)", "static (reserved word)", "void operator", "yield (reserved word)", "enum (reserved word)", "reserved word", [binding, naming]}}

Palavras com significado especial, como `let`, são _((palavras-chave))_ e não podem ser usadas como nomes de ligações. Também há várias palavras reservadas para uso em versões ((futuras)) do JavaScript, que também não podem ser usadas como nomes. A lista completa é bastante longa:

```{lang: "null"}
break case catch class const continue debugger default
delete do else enum export extends false finally for
function if implements import interface in instanceof let
new package private protected public return static super
switch this throw true try typeof var void while with yield
```

{{index [syntax, error]}}

Não se preocupe em memorizar essa lista. Quando a criação de uma ligação produzir um erro de sintaxe inesperado, verifique se você está tentando usar uma palavra reservada.

## O ambiente

{{index "standard environment", [browser, environment]}}

O conjunto de ligações e seus valores existentes em um dado momento é chamado de _((ambiente))_. Quando um programa começa, esse ambiente não está vazio. Ele sempre contém ligações que fazem parte do ((padrão)) da linguagem e, na maioria das vezes, também contém ligações que permitem interagir com o sistema ao redor. Por exemplo, em um browser, há funções para interagir com o site carregado e para ler entrada de ((mouse)) e ((teclado)).

## Funções

{{indexsee "application (of functions)", [function, application]}}
{{indexsee "invoking (of functions)", [function, application]}}
{{indexsee "calling (of functions)", [function, application]}}
{{index output, function, [function, application], [browser, environment]}}

Muitos dos valores fornecidos no ambiente padrão têm o tipo _((função))_. Uma função é um pedaço de programa encapsulado em um valor. Esses valores podem ser _aplicados_ para executar o programa encapsulado. Por exemplo, em um ambiente de browser, a ligação `prompt` contém uma função que mostra um pequeno ((diálogo)) pedindo entrada do usuário. Ela é usada assim:

```
prompt("Enter passcode");
```

{{figure {url: "img/prompt.png", alt: "Um diálogo solicitando 'enter passcode'", width: "8cm"}}}

{{index parameter, [function, application], [parentheses, arguments]}}

Executar uma função é chamado de _invocar_, _chamar_ ou _aplicar_. Você pode chamar uma função colocando parênteses após uma expressão que produza um valor de função. Normalmente você usará diretamente o nome da ligação que contém a função. Os valores entre os parênteses são passados para o programa dentro da função. No exemplo, a função `prompt` usa a string que fornecemos como texto exibido na caixa de diálogo. Valores passados para funções são chamados de _((argumentos))_. Diferentes funções podem precisar de diferentes quantidades ou tipos de argumentos.

A função `prompt` não é muito usada na programação web moderna, principalmente porque você não tem controle sobre a aparência da caixa de diálogo, mas pode ser útil em programas simples e experimentos.

## A função console.log

{{index "JavaScript console", "developer tools", "Node.js", "console.log", output, [browser, environment]}}

Nos exemplos, usei `console.log` para exibir valores. A maioria dos sistemas JavaScript (incluindo todos os browsers modernos e o Node.js) fornece uma função `console.log` que escreve seus argumentos em _algum_ dispositivo de saída de texto. Nos browsers, a saída aparece no ((console JavaScript)). Essa parte da interface do browser fica oculta por padrão, mas a maioria dos browsers a abre quando você pressiona F12 ou, no Mac, [command]{keyname}-[option]{keyname}-I. Se isso não funcionar, procure nos menus por uma opção chamada Ferramentas de Desenvolvedor ou similar.

{{if interactive

Ao executar os exemplos (ou seu próprio código) nas páginas deste livro, a saída de `console.log` será mostrada após o exemplo, em vez de no console do browser.

```
let x = 30;
console.log("the value of x is", x);
// → the value of x is 30
```

if}}

{{index [object, property], [property, access]}}

Embora nomes de ligações não possam conter ((ponto)), `console.log` tem um. Isso ocorre porque `console.log` não é uma ligação simples, mas uma expressão que obtém a propriedade `log` do valor armazenado na ligação `console`. Veremos exatamente o que isso significa no [Capítulo ?](data#properties).

{{id return_values}}
## Valores de retorno

{{index [comparison, "of numbers"], "return value", "Math.max function", maximum}}

Mostrar uma caixa de diálogo ou escrever texto na tela é um _((efeito colateral))_. Muitas funções são úteis por causa dos efeitos colaterais que produzem. Funções também podem produzir valores, e nesse caso não precisam ter efeitos colaterais para serem úteis. Por exemplo, a função `Math.max` recebe qualquer quantidade de números como argumentos e retorna o maior deles.

```
console.log(Math.max(2, 4));
// → 4
```

{{index [function, application], minimum, "Math.min function"}}

Quando uma função produz um valor, dizemos que ela _retorna_ esse valor. Qualquer coisa que produza um valor é uma ((expressão)) em JavaScript, o que significa que chamadas de função podem ser usadas dentro de expressões maiores. No código a seguir, uma chamada para `Math.min`, que é o oposto de `Math.max`, é usada como parte de uma expressão de soma:

```
console.log(Math.min(2, 4) + 100);
// → 102
```

O [Capítulo ?](functions) explicará como escrever suas próprias funções.

## Fluxo de controle

{{index "execution order", program, "control flow"}}

Quando seu programa contém mais de uma ((instrução)), elas são executadas como se fossem uma história, de cima para baixo. Por exemplo, o programa a seguir tem duas instruções. A primeira pede um número ao usuário, e a segunda, executada depois da primeira, mostra o ((quadrado)) desse número:

```
let theNumber = Number(prompt("Pick a number"));
console.log("Your number is the square root of " +
            theNumber * theNumber);
```

{{index [number, "conversion to"], "type coercion", "Number function", "String function", "Boolean function", [Boolean, "conversion to"]}}

A função `Number` converte um valor para número. Precisamos dessa conversão porque o resultado de `prompt` é uma string, e queremos um número. Existem funções semelhantes chamadas `String` e `Boolean` que convertem valores para esses tipos.

Aqui está uma representação esquemática simples do fluxo de controle linear:

{{figure {url: "img/controlflow-straight.svg", alt: "Diagrama mostrando uma seta reta", width: "4cm"}}}

## Execução condicional

{{index Boolean, ["control flow", conditional]}}

Nem todos os programas são estradas retas. Podemos, por exemplo, querer criar uma bifurcação onde o programa segue o caminho adequado dependendo da situação. Isso é chamado de _((execução condicional))_.

{{figure {url: "img/controlflow-if.svg", alt: "Diagrama de uma seta que se divide em duas e depois se junta novamente",width: "4cm"}}}

{{index [syntax, statement], "Number function", "if keyword"}}

A execução condicional é criada com a palavra-chave `if` em JavaScript. No caso simples, queremos que algum código seja executado se, e somente se, uma determinada condição for verdadeira. Podemos, por exemplo, querer mostrar o quadrado do valor apenas se ele realmente for um número:

```{test: wrap}
let theNumber = Number(prompt("Pick a number"));
if (!Number.isNaN(theNumber)) {
  console.log("Your number is the square root of " +
              theNumber * theNumber);
}
```

Com essa modificação, se você digitar "parrot", nada será exibido.

{{index [parentheses, statement]}}

A palavra-chave `if` executa ou ignora uma instrução dependendo do valor de uma expressão booleana. A expressão de decisão é escrita após a palavra-chave, entre parênteses, seguida pela instrução a ser executada.

{{index "Number.isNaN function"}}

A função `Number.isNaN` é uma função padrão do JavaScript que retorna `true` apenas se o argumento fornecido for `NaN`. A função `Number` retorna `NaN` quando recebe uma string que não representa um número válido. Assim, a condição significa "a menos que `theNumber` seja não-numérico, faça isto".

{{index grouping, "{} (block)", [braces, "block"]}}

A instrução após o `if` está envolvida por chaves (`{` e `}`) neste exemplo. As chaves podem ser usadas para agrupar qualquer número de instruções em uma única instrução, chamada _((bloco))_. Você poderia omiti-las aqui, já que há apenas uma instrução, mas para evitar ter que pensar sobre isso, a maioria dos programadores JavaScript as usa sempre. Seguiremos essa convenção na maior parte do livro, exceto em casos simples de uma linha.

```
if (1 + 1 == 2) console.log("It's true");
// → It's true
```

{{index "else keyword"}}

Frequentemente, não temos apenas código que executa quando a condição é verdadeira, mas também código para o caso contrário. Esse caminho alternativo é representado pela segunda seta no diagrama. Você pode usar a palavra-chave `else`, junto com `if`, para criar dois caminhos alternativos:

```{test: wrap}
let theNumber = Number(prompt("Pick a number"));
if (!Number.isNaN(theNumber)) {
  console.log("Your number is the square root of " +
              theNumber * theNumber);
} else {
  console.log("Hey. Why didn't you give me a number?");
}
```

{{index ["if keyword", chaining]}}

Se você tiver mais de dois caminhos, pode encadear múltiplos pares `if`/`else`. Veja:

```
let num = Number(prompt("Pick a number"));

if (num < 10) {
  console.log("Small");
} else if (num < 100) {
  console.log("Medium");
} else {
  console.log("Large");
}
```

O programa primeiro verifica se `num` é menor que 10. Se for, mostra `"Small"` e termina. Caso contrário, segue para o `else`, que contém outro `if`. Se a segunda condição (`< 100`) for verdadeira, o número está entre 10 e 99, e `"Medium"` é exibido. Caso contrário, o último `else` é escolhido.

O esquema desse programa é algo assim:

{{figure {url: "img/controlflow-nested-if.svg", alt: "Diagrama mostrando uma seta que se divide em duas, com uma das ramificações se dividindo novamente antes de todas se juntarem", width: "4cm"}}}

{{id loops}}
## Loops while e do

Considere um programa que exibe todos os ((números pares)) de 0 a 12. Uma forma de escrever isso é:

```
console.log(0);
console.log(2);
console.log(4);
console.log(6);
console.log(8);
console.log(10);
console.log(12);
```

{{index ["control flow", loop]}}

Isso funciona, mas a ideia de programar é fazer menos trabalho, não mais. Se precisássemos de todos os números pares menores que 1.000, essa abordagem seria inviável. Precisamos de uma forma de executar um trecho de código várias vezes. Essa forma de fluxo de controle é chamada de _((loop))_.

{{figure {url: "img/controlflow-loop.svg", alt: "Diagrama mostrando uma seta para um ponto que possui uma seta cíclica retornando a si mesma e outra seguindo adiante", width: "4cm"}}}

{{index [syntax, statement], "counter variable"}}

Loops permitem voltar a um ponto do programa e repeti-lo com o estado atual. Se combinarmos isso com uma ligação que conta, podemos fazer algo assim:

```
let number = 0;
while (number <= 12) {
  console.log(number);
  number = number + 2;
}
// → 0
// → 2
//   … etcetera
```

{{index "while loop", Boolean, [parentheses, statement]}}

Uma ((instrução)) que começa com `while` cria um loop. A palavra `while` é seguida por uma ((expressão)) entre parênteses e depois por uma instrução, como no `if`. O loop continua executando enquanto a expressão resultar em `true` quando convertida para Boolean.

{{index [state, in binding], [binding, as state]}}

A ligação `number` mostra como uma ((ligação)) pode acompanhar o progresso de um programa. A cada repetição, `number` recebe um valor 2 maior que o anterior. No início de cada repetição, ele é comparado com 12 para decidir se o trabalho terminou.

{{index exponentiation}}

Como exemplo útil, podemos escrever um programa que calcula 2^10^. Usamos duas ligações: uma para o resultado e outra para contar quantas vezes multiplicamos por 2.

```
let result = 1;
let counter = 0;
while (counter < 10) {
  result = result * 2;
  counter = counter + 1;
}
console.log(result);
// → 1024
```

O contador também poderia começar em `1` e usar `<= 10`, mas por motivos que ficarão claros no [Capítulo ?](data#array_indexing), é melhor se acostumar a contar a partir de 0.

{{index "** operator"}}

Note que JavaScript também tem o operador de exponenciação (`2 ** 10`), que você usaria em código real—mas isso estragaria o exemplo.

{{index "loop body", "do loop", ["control flow", loop]}}

Um loop `do` é semelhante ao `while`, com uma diferença: ele sempre executa o corpo pelo menos uma vez e só depois verifica a condição:

```
let yourName;
do {
  yourName = prompt("Who are you?");
} while (!yourName);
console.log("Hello " + yourName);
```

{{index [Boolean, "conversion to"], "! operator"}}

Esse programa obriga você a inserir um nome. Ele continuará perguntando até receber algo que não seja uma string vazia. O operador `!` converte o valor para Boolean antes de negá-lo, e todas as strings exceto `""` viram `true`. Assim, o loop continua até você fornecer um nome não vazio.

## Indentando código

{{index [code, "structure of"], [whitespace, indentation], "programming style"}}

Nos exemplos, adicionei espaços antes de instruções que fazem parte de outras. Esses espaços não são obrigatórios—o computador aceita o programa sem eles. Na verdade, até quebras de ((linha)) são opcionais.

O papel dessa ((indentação)) dentro de ((bloco))s é tornar a estrutura visível para humanos. Com blocos aninhados, fica difícil ver onde um termina e outro começa. Com indentação adequada, a forma visual do programa corresponde à sua estrutura. Eu prefiro dois espaços por bloco, mas há quem use quatro ou ((tabulação)). O importante é ser consistente.

```
if (false != true) {
  console.log("That makes sense.");
  if (1 < 2) {
    console.log("No surprise there.");
  }
}
```

A maioria dos ((editor))es de código[ (incluindo o deste livro)]{if interactive} ajuda a indentar automaticamente.

## Loops for

{{index [syntax, statement], "while loop", "counter variable"}}

Muitos loops seguem o padrão visto com `while`: criar um contador, testar uma condição e atualizar o contador.

{{index "for loop", loop}}

Como isso é comum, existe uma forma mais compacta: o loop `for`:

```
for (let number = 0; number <= 12; number = number + 2) {
  console.log(number);
}
// → 0
// → 2
//   … etcetera
```

{{index ["control flow", loop], state}}

Esse programa é equivalente ao exemplo anterior. A diferença é que tudo relacionado ao estado do loop está agrupado no `for`.

{{index [binding, as state], [parentheses, statement]}}

Os parênteses após `for` contêm dois ((ponto e vírgula))s. A primeira parte _inicializa_, a segunda _testa_ e a terceira _atualiza_ o estado do loop.

{{index exponentiation}}

Versão com `for` para calcular 2^10^:

```{test: wrap}
let result = 1;
for (let counter = 0; counter < 10; counter = counter + 1) {
  result = result * 2;
}
console.log(result);
// → 1024
```

## Saindo de um loop

{{index [loop, "termination of"], "break keyword"}}

O loop também pode terminar com `break`, que interrompe imediatamente:

```
for (let current = 20; ; current = current + 1) {
  if (current % 7 == 0) {
    console.log(current);
    break;
  }
}
// → 21
```

{{index "remainder operator", "% operator"}}

O operador de resto (`%`) ajuda a verificar divisibilidade.

{{index "for loop"}}

Nesse exemplo, o `for` não tem condição de parada—ele só termina com `break`.

Sem `break`, você teria um _((loop infinito))_, que nunca termina.

{{if interactive

Se isso acontecer nos exemplos, o navegador pode oferecer interromper o script.

if}}

{{index "continue keyword"}}

O `continue` pula para a próxima iteração do loop.

## Atualizando ligações de forma concisa

{{index assignment, "+= operator", "-= operator", "/= operator", "*= operator", [state, in binding], "side effect"}}

É comum atualizar uma ligação com base no valor anterior:

```{test: no}
counter = counter + 1;
```

Forma curta:

```{test: no}
counter += 1;
```

Também existem `*=`, `-=`, etc.

```
for (let number = 0; number <= 12; number += 2) {
  console.log(number);
}
```

{{index "++ operator", "-- operator"}}

E ainda mais curto: `counter++` e `counter--`.

## Dispatch com switch

{{index [syntax, statement], "conditional execution", dispatch, ["if keyword", chaining]}}

Código como:

```{test: no}
if (x == "value1") action1();
else if (x == "value2") action2();
else if (x == "value3") action3();
else defaultAction();
```

pode ser escrito com `switch`:

```
switch (prompt("What is the weather like?")) {
  case "rainy":
    console.log("Remember to bring an umbrella.");
    break;
  case "sunny":
    console.log("Dress lightly.");
  case "cloudy":
    console.log("Go outside.");
    break;
  default:
    console.log("Unknown weather type!");
    break;
}
```

{{index fallthrough, "break keyword", "case keyword", "default keyword"}}

O programa começa no `case` correspondente e continua até encontrar `break`. Cuidado para não esquecer o `break`.

## Uso de maiúsculas

{{index capitalization, [binding, naming], [whitespace, syntax]}}

Nomes não podem ter espaços, então usamos:

```{lang: null}
fuzzylittleturtle
fuzzy_little_turtle
FuzzyLittleTurtle
fuzzyLittleTurtle
```

{{index "camel case", "programming style", "underscore character"}}

O padrão em JavaScript é `fuzzyLittleTurtle` (camelCase). Seguiremos essa ((convenção)).

{{index "Number function", constructor}}

Às vezes a primeira letra é maiúscula (`Number`), indicando um construtor. Veremos depois. Por enquanto, ignore a aparente falta de ((consistência)).

## Comentários

{{index readability}}

Comentários são textos ignorados pelo computador.

{{index "slash character", "line comment"}}

Comentário de uma linha com `//`:

```{test: no}
let accountBalance = calculateBalance(account);
// It's a green hollow where a river sings
accountBalance.adjust();
// Madly catching white tatters in the grass.
let report = new Report();
// Where the sun on the proud mountain rings:
addToReport(accountBalance, report);
// It's a little valley, foaming like light in a glass.
```

{{index "block comment"}}

Comentários de bloco usam `/* */`:

```
/*
  Eu encontrei esse número pela primeira vez rabiscado atrás de um
  caderno antigo. Desde então, ele aparece em números de telefone
  e códigos de produtos. Parece gostar de mim, então decidi ficar com ele.
*/
const myNumber = 11213;
```

## Resumo

Um programa é feito de instruções, que contêm expressões. Instruções são executadas de cima para baixo.

Você pode alterar o fluxo com condicionais (`if`, `else`, `switch`) e loops (`while`, `do`, `for`).

Ligações armazenam dados e ajudam a manter estado. O ambiente é o conjunto dessas ligações.

Funções são valores que encapsulam código e podem ser chamadas com `nome(arg1, arg2)`.

## Exercícios

{{index exercises}}

Se você não tiver certeza de como testar suas soluções para os exercícios, consulte a [introdução](intro).

Cada exercício começa com uma descrição do problema. Leia essa descrição e tente resolver o exercício. Se você tiver dificuldades, considere ler as dicas [após o exercício]{if interactive}[no [final do livro](hints)]{if book}. Você pode encontrar soluções completas para os exercícios online em [*https://eloquentjavascript.net/code*](https://eloquentjavascript.net/code#2). Se quiser aprender algo com os exercícios, recomendo olhar as soluções apenas depois de resolvê-los, ou pelo menos depois de ter tentado bastante a ponto de ficar com uma leve dor de cabeça.

### Fazendo loop em um triângulo

{{index "triangle (exercise)"}}

Escreva um ((loop)) que faça sete chamadas a `console.log` para gerar o seguinte triângulo:

```{lang: null}
#
##
###
####
#####
######
#######
```

{{index [string, length]}}

Pode ser útil saber que você pode obter o comprimento de uma string escrevendo `.length` após ela.

```
let abc = "abc";
console.log(abc.length);
// → 3
```

{{if interactive

A maioria dos exercícios contém um trecho de código que você pode modificar para resolver o exercício. Lembre-se de que você pode clicar nos blocos de código para editá-los.

```
// Seu código aqui.
```

if}}

{{hint

{{index "triangle (exercise)"}}

Você pode começar com um programa que imprime os números de 1 a 7, o que pode ser obtido fazendo algumas modificações no [exemplo de impressão de números pares](program_structure#loops) apresentado anteriormente no capítulo, onde o loop `for` foi introduzido.

Agora considere a equivalência entre números e strings de caracteres cerquilha. Você pode ir de 1 para 2 adicionando 1 (`+= 1`). Você pode ir de `"#"` para `"##"` adicionando um caractere (`+= "#"`). Assim, sua solução pode seguir de perto o programa de impressão de números.

hint}}

### FizzBuzz

{{index "FizzBuzz (exercise)", loop, "conditional execution"}}

Escreva um programa que use `console.log` para imprimir todos os números de 1 a 100, com duas exceções. Para números divisíveis por 3, imprima `"Fizz"` em vez do número, e para números divisíveis por 5 (e não por 3), imprima `"Buzz"` em vez dele.

Quando isso estiver funcionando, modifique seu programa para imprimir `"FizzBuzz"` para números que sejam divisíveis por 3 e por 5 (e ainda imprimir `"Fizz"` ou `"Buzz"` para números divisíveis apenas por um deles).

(Isso é, na verdade, uma ((pergunta de entrevista)) que já foi usada para eliminar uma porcentagem significativa de candidatos a programador. Então, se você resolveu, seu valor no mercado de trabalho acabou de subir.)

{{if interactive

```
// Seu código aqui.
```

if}}

{{hint

{{index "FizzBuzz (exercise)", "remainder operator", "% operator"}}

Percorrer os números é claramente um trabalho de loop, e decidir o que imprimir é uma questão de execução condicional. Lembre-se do truque de usar o operador de resto (`%`) para verificar se um número é divisível por outro (ou seja, se o resto é zero).

Na primeira versão, há três resultados possíveis para cada número, então você terá que criar uma cadeia de `if`/`else if`/`else`.

{{index "|| operator", ["if keyword", chaining]}}

A segunda versão do programa tem uma solução direta e uma mais esperta. A solução simples é adicionar outro “ramo” condicional para testar exatamente a condição dada. Para a solução mais esperta, construa uma string contendo a(s) palavra(s) a serem exibidas e imprima essa string ou o número caso não haja palavra, possivelmente fazendo bom uso do operador `||`.

hint}}

### Tabuleiro de xadrez

{{index "chessboard (exercise)", loop, [nesting, "of loops"], "newline character"}}

Escreva um programa que crie uma string que represente uma grade 8×8, usando caracteres de nova linha para separar as linhas. Em cada posição da grade há um espaço ou um caractere "#". Os caracteres devem formar um tabuleiro de xadrez.

Passar essa string para `console.log` deve mostrar algo como isto:

```{lang: null}
 # # # #
# # # #
 # # # #
# # # #
 # # # #
# # # #
 # # # #
# # # #
```

Quando você tiver um programa que gere esse padrão, defina uma variável `size = 8` e altere o programa para que funcione para qualquer valor de `size`, gerando uma grade com a largura e altura informadas.

{{if interactive

```
// Seu código aqui.
```

if}}

{{hint

{{index "chess board (exercise)"}}

Você pode construir a string começando com uma string vazia (`""`) e adicionando caracteres repetidamente. Um caractere de nova linha é escrito como `"\n"`.

{{index [nesting, "of loops"], [braces, "block"]}}

Para trabalhar com duas ((dimensões)), você precisará de um ((loop)) dentro de outro loop. Coloque chaves ao redor dos corpos de ambos os loops para facilitar a visualização de onde começam e terminam. Tente identar corretamente esses blocos. A ordem dos loops deve seguir a ordem em que construímos a string (linha por linha, da esquerda para a direita, de cima para baixo). Assim, o loop externo trata das linhas, e o loop interno trata dos caracteres de cada linha.

{{index "counter variable", "remainder operator", "% operator"}}

Você precisará de duas variáveis para acompanhar o progresso. Para saber se deve colocar um espaço ou um caractere de cerquilha em uma determinada posição, você pode testar se a soma dos dois contadores é par (`% 2`).

Finalizar uma linha adicionando um caractere de nova linha deve acontecer após a linha ter sido construída, então faça isso depois do loop interno, mas ainda dentro do loop externo.

hint}}
