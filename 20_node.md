{{meta {code_links: ["code/file_server.mjs"]}}}

# Node.js

{{quote {author: "Master Yuan-Ma", title: "The Book of Programming", chapter: true}

Um estudante perguntou: “Os programadores de antigamente usavam apenas máquinas simples e nenhuma linguagem de programação, ainda assim criavam programas belíssimos. Por que usamos máquinas e linguagens de programação complicadas?” Fu-Tzu respondeu: “Os construtores de antigamente usavam apenas gravetos e argila, ainda assim faziam belas cabanas.”

quote}}

{{index "Yuan-Ma", "Book of Programming"}}

{{figure {url: "img/chapter_picture_20.jpg", alt: "Ilustração mostrando um poste telefônico com um emaranhado de fios indo em todas as direções", chapter: "framed"}}}

{{index "command line"}}

Até agora, usamos a linguagem JavaScript em um único ambiente: o browser. Este capítulo e o [próximo](skillsharing) vão introduzir brevemente o ((Node.js)), um programa que permite aplicar suas habilidades em JavaScript fora do browser. Com ele, você pode construir desde pequenas ferramentas de linha de comando até ((servidor))es HTTP que alimentam ((site))s dinâmicos.

Esses capítulos têm como objetivo ensinar os principais conceitos usados pelo Node.js e dar informações suficientes para escrever programas úteis para ele. Eles não tentam ser um tratamento completo, nem mesmo aprofundado, da plataforma.

{{if interactive

Enquanto você podia executar o código dos capítulos anteriores diretamente nestas páginas, porque era JavaScript puro ou voltado para o browser, os exemplos deste capítulo são escritos para Node e frequentemente não vão funcionar no browser.

if}}

Se quiser acompanhar e executar o código deste capítulo, você precisará instalar o Node.js versão 18 ou superior. Para isso, acesse [_https://nodejs.org_](https://nodejs.org) e siga as instruções de instalação para o seu sistema operacional. Você também pode encontrar mais ((documentação)) sobre Node.js lá.

## Contexto

{{index responsiveness, input, [network, speed]}}

Ao construir sistemas que se comunicam pela rede, a forma como você gerencia entrada e ((saída))—isto é, a leitura e escrita de dados de e para a rede e o ((disco rígido))—pode fazer uma grande diferença na rapidez com que um sistema responde ao usuário ou a requisições de rede.

{{index ["asynchronous programming", "in Node.js"]}}

Nesses programas, a programação assíncrona costuma ser útil. Ela permite que o programa envie e receba dados de múltiplos dispositivos ao mesmo tempo, sem gerenciamento complicado de threads e sincronização.

{{index "programming language", "Node.js", standard}}

O Node foi inicialmente concebido com o objetivo de tornar a programação assíncrona fácil e conveniente. JavaScript se adapta bem a um sistema como o Node. É uma das poucas linguagens de programação que não possui uma forma embutida de fazer entrada e saída. Assim, JavaScript pôde se encaixar na abordagem um tanto excêntrica do Node para programação de rede e de sistema de arquivos sem acabar com duas interfaces inconsistentes. Em 2009, quando o Node estava sendo projetado, as pessoas já faziam programação baseada em callback no browser, então a ((comunidade)) da linguagem já estava acostumada com um estilo assíncrono.

## O comando node

{{index "node program"}}

Quando o ((Node.js)) é instalado em um sistema, ele fornece um programa chamado `node`, que é usado para executar arquivos JavaScript. Suponha que você tenha um arquivo `hello.js`, contendo este código:

```
let message = "Hello world";
console.log(message);
```

Você pode então executar `node` a partir da ((linha de comando)) assim para rodar o programa:

```{lang: null}
$ node hello.js
Hello world
```

{{index "console.log"}}

O método `console.log` no Node faz algo semelhante ao que faz no browser. Ele imprime um texto. Mas no Node, o texto vai para o fluxo de ((saída padrão)) do processo, em vez do ((console JavaScript)) do browser. Ao executar `node` pela linha de comando, isso significa que você vê os valores registrados no seu ((terminal)).

{{index "node program", "read-eval-print loop"}}

Se você executar `node` sem fornecer um arquivo, ele oferece um prompt onde você pode digitar código JavaScript e ver imediatamente o resultado.

```{lang: null}
$ node
> 1 + 1
2
> [-1, -2, -3].map(Math.abs)
[1, 2, 3]
> process.exit(0)
$
```

{{index "process object", "global scope", [binding, global], "exit method", "status code"}}

O binding `process`, assim como o `console`, está disponível globalmente no Node. Ele fornece várias formas de inspecionar e manipular o programa atual. O método `exit` encerra o processo e pode receber um código de status de saída, que informa ao programa que iniciou o `node` (neste caso, o shell da linha de comando) se o programa terminou com sucesso (código zero) ou encontrou um erro (qualquer outro código).

{{index "command line", "argv property"}}

Para encontrar os argumentos de linha de comando fornecidos ao seu script, você pode ler `process.argv`, que é um array de strings. Note que ele também inclui o nome do comando `node` e o nome do seu script, então os argumentos reais começam no índice 2. Se `showargv.js` contiver a instrução `console.log(process.argv)`, você pode executá-lo assim:

```{lang: null}
$ node showargv.js one --and two
["node", "/tmp/showargv.js", "one", "--and", "two"]
```

{{index [binding, global]}}

Todos os bindings globais ((padrão)) do JavaScript, como `Array`, `Math` e `JSON`, também estão presentes no ambiente do Node. Funcionalidades relacionadas ao browser, como `document` ou `prompt`, não estão.

## Módulos

{{index "Node.js", "global scope", "module loader"}}

Além dos bindings mencionados, como `console` e `process`, o Node coloca poucos bindings adicionais no escopo global. Se você quiser acessar funcionalidades embutidas, precisa solicitá-las ao sistema de módulos.

{{index "require function"}}

O Node começou usando o sistema de módulos ((CommonJS)), baseado na função `require`, que vimos no [Capítulo ?](modules#commonjs). Ele ainda usa esse sistema por padrão ao carregar um arquivo `.js`.

{{index "import keyword", "ES modules"}}

Mas hoje o Node também suporta o sistema de módulos ES mais moderno. Quando o nome de um script termina em `.mjs`, ele é considerado desse tipo, e você pode usar `import` e `export` nele (mas não `require`). Usaremos módulos ES neste capítulo.

{{index [path, "filesystem"], "relative path", resolution}}

Ao importar um módulo—seja com `require` ou `import`—o Node precisa resolver a string fornecida para um ((arquivo)) real que ele possa carregar. Nomes que começam com `/`, `./` ou `../` são resolvidos como arquivos, relativos ao caminho do módulo atual. Aqui, `.` representa o diretório atual, `../` um diretório acima, e `/` a raiz do sistema de arquivos. Se você pedir `"./graph.mjs"` a partir do arquivo `/tmp/robot/robot.mjs`, o Node tentará carregar o arquivo `/tmp/robot/graph.mjs`.

{{index "node_modules directory", directory}}

Quando uma string que não parece um caminho relativo ou absoluto é importada, presume-se que ela se refere a um ((módulo)) embutido ou a um módulo instalado em um diretório `node_modules`. Por exemplo, importar `"node:fs"` lhe dará o módulo de sistema de arquivos embutido do Node. Importar `"robot"` pode tentar carregar a biblioteca encontrada em `node_modules/robot/`. É comum instalar essas bibliotecas usando ((NPM)), ao qual voltaremos em breve.

{{index "import keyword", "Node.js", "garble example"}}

Vamos montar um pequeno projeto com dois arquivos. O primeiro, chamado `main.mjs`, define um script que pode ser chamado pela ((linha de comando)) para inverter uma string.

```
import {reverse} from "./reverse.mjs";

// O índice 2 contém o primeiro argumento real da linha de comando
let argument = process.argv[2];

console.log(reverse(argument));
```

{{index reuse, "Array.from function", "join method"}}

O arquivo `reverse.mjs` define uma biblioteca para inverter strings, que pode ser usada tanto por essa ferramenta de linha de comando quanto por outros scripts que precisem de acesso direto a uma função de inversão de string.

```
export function reverse(string) {
  return Array.from(string).reverse().join("");
}
```

{{index "export keyword", "ES modules", [interface, module]}}

Lembre-se de que `export` é usado para declarar que um binding faz parte da interface do módulo. Isso permite que `main.mjs` importe e use a função.

Agora podemos chamar nossa ferramenta assim:

```{lang: null}
$ node main.mjs JavaScript
tpircSavaJ
```

## Instalando com NPM

{{index NPM, "Node.js", "npm program", library}}

O NPM, apresentado no [Capítulo ?](modules#modules_npm), é um repositório online de ((módulo))s JavaScript, muitos dos quais são escritos especificamente para Node. Quando você instala o Node no seu computador, também recebe o comando `npm`, que pode ser usado para interagir com esse repositório.

{{index "ini package"}}

O principal uso do NPM é ((baixar)) pacotes. Vimos o pacote `ini` no [Capítulo ?](modules#modules_ini). Podemos usar o NPM para buscar e instalar esse pacote no nosso computador.

```{lang: null}
$ npm install ini
added 1 package in 723ms

$ node
> const {parse} = require("ini");
> parse("x = 1\ny = 2");
{ x: '1', y: '2' }
```

{{index "require function", "node_modules directory", "npm program"}}

Após executar `npm install`, o ((NPM)) terá criado um diretório chamado `node_modules`. Dentro dele haverá um diretório `ini` que contém a ((biblioteca)). Você pode abri-lo e ver o código. Quando importamos `"ini"`, essa biblioteca é carregada, e podemos chamar sua propriedade `parse` para interpretar um arquivo de configuração.

Por padrão, o NPM instala pacotes no diretório atual em vez de um local central. Se você está acostumado a outros gerenciadores de pacotes, isso pode parecer incomum, mas tem vantagens—coloca cada aplicação no controle total dos pacotes que instala e facilita gerenciar versões e limpar tudo ao remover uma aplicação.

### Arquivos de pacote

{{index "package.json", dependency}}

Após executar `npm install` para instalar algum pacote, você encontrará não apenas um diretório `node_modules`, mas também um arquivo chamado `package.json` no diretório atual. Recomenda-se ter esse arquivo para cada projeto. Você pode criá-lo manualmente ou executar `npm init`. Esse arquivo contém informações sobre o projeto, como nome e ((versão)), e lista suas dependências.

A simulação do robô do [Capítulo ?](robot), modularizada no exercício do [Capítulo ?](modules#modular_robot), pode ter um arquivo `package.json` assim:

```{lang: "json"}
{
  "author": "Marijn Haverbeke",
  "name": "eloquent-javascript-robot",
  "description": "Simulation of a package-delivery robot",
  "version": "1.0.0",
  "main": "run.mjs",
  "dependencies": {
    "dijkstrajs": "^1.0.1",
    "random-item": "^1.0.0"
  },
  "license": "ISC"
}
```

{{index "npm program", tool}}

Quando você executa `npm install` sem especificar um pacote, o NPM instala as dependências listadas em `package.json`. Quando você instala um pacote específico que ainda não está listado como dependência, o NPM o adiciona ao `package.json`.

### Versões

{{index "package.json", dependency, evolution}}

Um arquivo `package.json` lista tanto a ((versão)) do próprio programa quanto as versões de suas dependências. Versões são uma forma de lidar com o fato de que ((pacote))s evoluem separadamente, e código escrito para funcionar com um pacote em determinado momento pode não funcionar com uma versão posterior modificada.

{{index compatibility}}

O NPM exige que seus pacotes sigam um esquema chamado _((versionamento semântico))_, que codifica informações sobre quais versões são _compatíveis_ (não quebram a interface antiga) no número da versão. Uma versão semântica consiste em três números separados por pontos, como `2.3.0`. Sempre que nova funcionalidade é adicionada, o número do meio deve ser incrementado. Sempre que a compatibilidade é quebrada, de modo que código existente possa não funcionar com a nova versão, o primeiro número deve ser incrementado.

{{index "caret character"}}

Um caractere de acento circunflexo (`^`) antes do número de versão de uma dependência em `package.json` indica que qualquer versão compatível com aquele número pode ser instalada. Por exemplo, `"^2.3.0"` significa que qualquer versão maior ou igual a 2.3.0 e menor que 3.0.0 é permitida.

{{index publishing}}

O comando `npm` também é usado para publicar novos pacotes ou novas versões de pacotes. Se você executar `npm publish` em um ((diretório)) que tenha um arquivo `package.json`, ele publicará um pacote com o nome e a versão listados no arquivo JSON no registro. Qualquer pessoa pode publicar pacotes no NPM—desde que use um nome que ainda não esteja em uso, já que não seria bom se pessoas aleatórias pudessem atualizar pacotes existentes.

Este livro não vai se aprofundar mais nos detalhes de uso do ((NPM)). Consulte [_https://npmjs.com_](https://npmjs.com) para mais documentação e para buscar pacotes.

## O módulo filesystem

{{index directory, "node:fs package", "Node.js", [file, access]}}

Um dos módulos embutidos mais usados no Node é o módulo `node:fs`, que significa _((sistema de arquivos))_. Ele exporta funções para trabalhar com arquivos e diretórios.

{{index "readFile function", "callback function"}}

Por exemplo, a função `readFile` lê um arquivo e então chama um callback com o conteúdo do arquivo.

```
import {readFile} from "node:fs";
readFile("file.txt", "utf8", (error, text) => {
  if (error) throw error;
  console.log("O arquivo contém:", text);
});
```

{{index "Buffer class"}}

O segundo argumento de `readFile` indica a _((codificação de caracteres))_ usada para decodificar o arquivo em uma string. Existem várias formas de codificar ((texto)) em ((dados binários)), mas a maioria dos sistemas modernos usa ((UTF-8)). A menos que você tenha motivos para acreditar que outra codificação está sendo usada, passe `"utf8"` ao ler um arquivo de texto. Se você não passar uma codificação, o Node assumirá que você quer os dados binários e retornará um objeto `Buffer` em vez de uma string. Esse é um ((objeto semelhante a array)) que contém números representando os bytes (pedaços de 8 bits) nos arquivos.

```
import {readFile} from "node:fs";
readFile("file.txt", (error, buffer) => {
  if (error) throw error;
  console.log("O arquivo continha", buffer.length, "bytes.",
              "O primeiro byte é:", buffer[0]);
});
```

{{index "writeFile function", "filesystem", [file, access]}}

Uma função semelhante, `writeFile`, é usada para escrever um arquivo no disco.

```
import {writeFile} from "node:fs";
writeFile("graffiti.txt", "Node esteve aqui", err => {
  if (err) console.log(`Falha ao escrever arquivo: ${err}`);
  else console.log("Arquivo escrito.");
});
```

{{index "Buffer class", "character encoding"}}

Aqui não foi necessário especificar a codificação—`writeFile` assume que, ao receber uma string em vez de um objeto `Buffer`, deve gravá-la como texto usando sua codificação padrão, que é ((UTF-8)).

{{index "node:fs package", "readdir function", "stat function", "rename function", "unlink function"}}

O módulo `node:fs` contém muitas outras funções úteis: `readdir` fornece os arquivos em um ((diretório)) como um array de strings, `stat` obtém informações sobre um arquivo, `rename` renomeia um arquivo, `unlink` remove um arquivo, e assim por diante. Veja a documentação em [_https://nodejs.org_](https://nodejs.org) para detalhes.

{{index ["asynchronous programming", "in Node.js"], "Node.js", "error handling", "callback function"}}

A maioria dessas funções recebe um callback como último parâmetro, que é chamado com um erro (primeiro argumento) ou com um resultado bem-sucedido (segundo). Como vimos no [Capítulo ?](async), esse estilo tem desvantagens—principalmente o fato de que o tratamento de erros se torna verboso e propenso a falhas.

{{index "Promise class", "node:fs/promises package"}}

O módulo `node:fs/promises` exporta a maioria das mesmas funções do antigo `node:fs`, mas usa promises em vez de callbacks.

```
import {readFile} from "node:fs/promises";
readFile("file.txt", "utf8")
  .then(text => console.log("O arquivo contém:", text));
```

{{index "synchronous programming", "node:fs package", "readFileSync function"}}

Às vezes você não precisa de assincronicidade e ela só atrapalha. Muitas funções em `node:fs` também têm uma variante síncrona, com o mesmo nome acrescido de `Sync`. Por exemplo, a versão síncrona de `readFile` se chama `readFileSync`.

```
import {readFileSync} from "node:fs";
console.log("O arquivo contém:",
            readFileSync("file.txt", "utf8"));
```

{{index optimization, performance, blocking}}

Note que, enquanto uma operação síncrona está sendo executada, seu programa fica totalmente parado. Se ele precisar responder ao usuário ou a outras máquinas na rede, ficar preso em uma ação síncrona pode causar atrasos incômodos.

## O módulo HTTP

{{index "Node.js", "node:http package", [HTTP, server]}}

Outro módulo central é o `node:http`. Ele fornece funcionalidades para executar um ((servidor)) HTTP.

{{index "listening (TCP)", "listen method", "createServer function"}}

Isso é tudo que é necessário para iniciar um servidor HTTP:

```
import {createServer} from "node:http";
let server = createServer((request, response) => {
  response.writeHead(200, {"Content-Type": "text/html"});
  response.write(`
    <h1>Olá!</h1>
    <p>Você pediu <code>${request.url}</code></p>`);
  response.end();
});
server.listen(8000);
console.log("Escutando! (porta 8000)");
```

{{index port, localhost}}

Se você executar esse script na sua máquina, pode apontar seu browser para [_http://localhost:8000/hello_](http://localhost:8000/hello) para fazer uma requisição ao seu servidor. Ele responderá com uma pequena página HTML.

{{index "createServer function", HTTP}}

A função passada como argumento para `createServer` é chamada sempre que um cliente se conecta ao servidor. Os bindings `request` e `response` são objetos que representam os dados de entrada e saída. O primeiro contém informações sobre a ((requisição)), como sua propriedade `url`, que indica a URL para a qual a requisição foi feita.

Quando você abre essa página no browser, ele envia uma requisição para o seu próprio computador. Isso faz com que a função do servidor seja executada e envie uma resposta, que você então vê no browser.

{{index "200 (HTTP status code)", "Content-Type header", "writeHead method"}}

Para enviar algo ao cliente, você chama métodos no objeto `response`. O primeiro, `writeHead`, escreve os ((cabeçalho))s da ((resposta)) (veja [Capítulo ?](http#headers)). Você fornece o código de status (200 para “OK” neste caso) e um objeto com os valores dos cabeçalhos. O exemplo define o cabeçalho `Content-Type` para informar ao cliente que enviaremos um documento HTML.

{{index "writable stream", "body (HTTP)", stream, "write method", "end method"}}

Em seguida, o corpo da resposta (o documento em si) é enviado com `response.write`. Você pode chamar esse método várias vezes se quiser enviar a resposta em partes—por exemplo, para transmitir dados ao cliente conforme eles ficam disponíveis. Por fim, `response.end` sinaliza o fim da resposta.

{{index "listen method"}}

A chamada para `server.listen` faz com que o ((servidor)) comece a aguardar conexões na ((porta)) 8000. É por isso que você precisa se conectar a _localhost:8000_ para falar com esse servidor, em vez de apenas _localhost_, que usaria a porta padrão 80.

{{index "Node.js", "kill process"}}

Quando você executa esse script, o processo fica ali esperando. Quando um script está ouvindo eventos—neste caso, conexões de rede—o `node` não sai automaticamente ao chegar ao fim do script. Para encerrá-lo, pressione [ctrl]{keyname}-C.

{{index [method, HTTP]}}

Um ((servidor)) web real geralmente faz mais do que o do exemplo—ele observa o ((método)) da requisição (propriedade `method`) para ver qual ação o cliente quer realizar e olha a ((URL)) da requisição para descobrir em qual recurso essa ação está sendo executada. Veremos um servidor mais avançado [mais adiante neste capítulo](node#file_server).

{{index "node:http package", "request function", "fetch function", [HTTP, client]}}

O módulo `node:http` também fornece uma função `request` que pode ser usada para fazer requisições HTTP. No entanto, ela é bem mais complicada de usar do que `fetch`, que vimos no [Capítulo ?](http). Felizmente, `fetch` também está disponível no Node como binding global. A menos que você queira fazer algo muito específico, como processar o documento de resposta em partes conforme os dados chegam pela rede, recomendo usar `fetch`.

## Streams

{{index "Node.js", stream, "writable stream", "callback function", ["asynchronous programming", "in Node.js"], "write method", "end method", "Buffer class"}}

O objeto de resposta no servidor HTTP é um exemplo de _writable stream_ (fluxo de escrita), um conceito amplamente usado no Node. Esses objetos têm um método `write` que pode receber uma string ou um objeto `Buffer` para escrever algo no fluxo. O método `end` fecha o fluxo e opcionalmente recebe um valor para escrever antes de fechar. Ambos também podem receber um callback como argumento adicional, que será chamado quando a escrita ou o fechamento terminar.

{{index "createWriteStream function", "writeFile function", [file, stream]}}

É possível criar um fluxo de escrita apontando para um arquivo com a função `createWriteStream` do módulo `node:fs`. Você pode então usar o método `write` no objeto resultante para escrever o arquivo em partes, em vez de tudo de uma vez, como em `writeFile`.

{{index "createServer function", "request function", "event handling", "readable stream"}}

_Readable ((stream))s_ são um pouco mais complexos. O argumento `request` do callback do servidor HTTP é um fluxo de leitura. A leitura de um fluxo é feita usando manipuladores de eventos, em vez de métodos.

{{index "on method", "addEventListener method"}}

Objetos que emitem eventos no Node têm um método chamado `on`, semelhante ao método `addEventListener` no browser. Você fornece um nome de evento e uma função, e ele registra essa função para ser chamada sempre que o evento ocorrer.

{{index "createReadStream function", "data event", "end event", "readable stream"}}

Readable ((stream))s têm eventos `"data"` e `"end"`. O primeiro é disparado sempre que dados chegam, e o segundo quando o fluxo chega ao fim. Esse modelo é mais adequado para _streaming_ de dados que podem ser processados imediatamente, mesmo quando o documento completo ainda não está disponível. Um arquivo pode ser lido como fluxo com `createReadStream` de `node:fs`.

{{index "upcasing server example", capitalization, "toUpperCase method"}}

Este código cria um ((servidor)) que lê corpos de requisição e os envia de volta ao cliente em texto todo em maiúsculas:

```
import {createServer} from "node:http";
createServer((request, response) => {
  response.writeHead(200, {"Content-Type": "text/plain"});
  request.on("data", chunk =>
    response.write(chunk.toString().toUpperCase()));
  request.on("end", () => response.end());
}).listen(8000);
```

{{index "Buffer class", "toString method"}}

O valor `chunk` passado ao manipulador de dados será um `Buffer` binário. Podemos convertê-lo para string decodificando como UTF-8 com o método `toString`.

O código a seguir, quando executado com o servidor de maiúsculas ativo, enviará uma requisição a esse servidor e exibirá a resposta:

```
fetch("http://localhost:8000/", {
  method: "POST",
  body: "Hello server"
}).then(resp => resp.text()).then(console.log);
// → HELLO SERVER
```

{{id file_server}}

## Um servidor de arquivos

{{index "file server example", "Node.js", [HTTP, server]}}

Vamos combinar nosso conhecimento sobre ((servidor))es HTTP e trabalho com o ((sistema de arquivos)) para criar uma ponte entre os dois: um servidor HTTP que permite ((acesso remoto)) a um sistema de arquivos. Esse tipo de servidor tem vários usos—permite que aplicações web armazenem e compartilhem dados, ou que um grupo de pessoas tenha acesso compartilhado a vários arquivos.

{{index [path, URL], "GET method", "PUT method", "DELETE method", [file, resource]}}

Ao tratar arquivos como ((recurso))s HTTP, os métodos `GET`, `PUT` e `DELETE` podem ser usados para ler, escrever e apagar arquivos, respectivamente. Vamos interpretar o caminho na requisição como o caminho do arquivo ao qual a requisição se refere.

{{index [path, "filesystem"], "relative path"}}

Provavelmente não queremos compartilhar todo o nosso sistema de arquivos, então vamos interpretar esses caminhos como começando no ((diretório)) de trabalho do servidor, que é o diretório onde ele foi iniciado. Se eu executar o servidor em `/tmp/public/` (ou `C:\tmp\public\` no Windows), então uma requisição para `/file.txt` deve se referir a `/tmp/public/file.txt` (ou `C:\tmp\public\file.txt`).

{{index "file server example", "Node.js", "methods object", "Promise class"}}

Vamos construir o programa aos poucos, usando um objeto chamado `methods` para armazenar as funções que lidam com os diferentes métodos HTTP. Os manipuladores são funções `async` que recebem o objeto de requisição e retornam uma promise que resolve para um objeto que descreve a resposta.

```{includeCode: ">code/file_server.mjs"}
import {createServer} from "node:http";

const methods = Object.create(null);

createServer((request, response) => {
  let handler = methods[request.method] || notAllowed;
  handler(request).catch(error => {
    if (error.status != null) return error;
    return {body: String(error), status: 500};
  }).then(({body, status = 200, type = "text/plain"}) => {
    response.writeHead(status, {"Content-Type": type});
    if (body?.pipe) body.pipe(response);
    else response.end(body);
  });
}).listen(8000);

async function notAllowed(request) {
  return {
    status: 405,
    body: `Method ${request.method} not allowed.`
  };
}
```

{{index "405 (HTTP status code)"}}

Isso inicia um servidor que apenas retorna respostas de erro 405, que é o código usado para indicar que o servidor se recusa a lidar com determinado método.

{{index "500 (HTTP status code)", "error handling", "error response"}}

Quando a promise de um manipulador é rejeitada, o `catch` transforma o erro em um objeto de resposta, se ainda não for um, para que o servidor possa enviar uma resposta de erro ao cliente.

{{index "200 (HTTP status code)", "Content-Type header"}}

O campo `status` pode ser omitido, caso em que assume 200 (OK). O tipo de conteúdo, na propriedade `type`, também pode ser omitido, e a resposta será considerada texto simples.

{{index "end method", "pipe method", stream}}

Quando o valor de `body` é um ((stream)) legível, ele terá um método `pipe` que podemos usar para encaminhar todo o conteúdo para um ((stream)) de escrita. Caso contrário, assume-se que seja `null`, uma string ou um buffer, e ele é passado diretamente para o método `end` da ((resposta)).

{{index [path, URL], "urlPath function", "URL class", parsing, [escaping, "in URLs"], "decodeURIComponent function", "startsWith method"}}

Para descobrir qual caminho de arquivo corresponde a uma URL de requisição, a função `urlPath` usa a classe `URL` (também presente no browser) para fazer o parse. Esse construtor espera uma URL completa, então fornecemos um domínio fictício. Ele extrai o pathname, como `"/file.txt"`, decodifica para remover códigos de escape como `%20`, e resolve em relação ao diretório de trabalho.

```{includeCode: ">code/file_server.mjs"}
import {resolve, sep} from "node:path";

const baseDirectory = process.cwd();

function urlPath(url) {
  let {pathname} = new URL(url, "http://d");
  let path = resolve(decodeURIComponent(pathname).slice(1));
  if (path != baseDirectory &&
      !path.startsWith(baseDirectory + sep)) {
    throw {status: 403, body: "Forbidden"};
  }
  return path;
}
```

Assim que você permite que um programa aceite requisições de rede, precisa se preocupar com ((segurança)). Nesse caso, se não tomarmos cuidado, podemos expor todo o nosso ((sistema de arquivos)).

Caminhos de arquivo são strings no Node. Para mapeá-los a arquivos reais, há bastante interpretação envolvida. Caminhos podem incluir `../` para se referir a diretórios pai. Uma fonte óbvia de problemas seria requisições como `/../secret_file`.

{{index "node:path package", "resolve function", "cwd function", "process object", "403 (HTTP status code)", "sep binding", ["backslash character", "as path separator"], "slash character"}}

Para evitar isso, `urlPath` usa `resolve` de `node:path`, que resolve caminhos relativos. Depois verifica se o resultado está _dentro_ do diretório de trabalho. A função `process.cwd` retorna esse diretório. O binding `sep` é o separador de caminho do sistema—barra invertida no Windows e barra normal na maioria dos outros. Se o caminho não começa com o diretório base, a função lança um erro com status 403.

{{index "file server example", "Node.js", "GET method", [file, resource]}}

Vamos configurar o método `GET` para retornar uma lista de arquivos ao ler um ((diretório)) e o conteúdo do arquivo ao ler um arquivo normal.

{{index "media type", "Content-Type header", "mime-types package"}}

Uma questão é qual `Content-Type` usar ao retornar arquivos. Como eles podem ser qualquer coisa, não podemos usar um tipo fixo. O ((NPM)) ajuda aqui. O pacote `mime-types` conhece o tipo correto para muitas ((extensão de arquivo))s.

{{index "npm program"}}

O seguinte comando instala uma versão específica de `mime`:

```{lang: null}
$ npm install mime-types@2.1.0
```

{{index "404 (HTTP status code)", "stat function", [file, resource]}}

Quando um arquivo não existe, o código HTTP correto é 404. Usaremos `stat` para verificar existência e tipo.

```{includeCode: ">code/file_server.mjs"}
import {createReadStream} from "node:fs";
import {stat, readdir} from "node:fs/promises";
import {lookup} from "mime-types";

methods.GET = async function(request) {
  let path = urlPath(request.url);
  let stats;
  try {
    stats = await stat(path);
  } catch (error) {
    if (error.code != "ENOENT") throw error;
    else return {status: 404, body: "Arquivo não encontrado"};
  }
  if (stats.isDirectory()) {
    return {body: (await readdir(path)).join("\n")};
  } else {
    return {body: createReadStream(path),
            type: lookup(path)};
  }
};
```

{{index "createReadStream function", ["asynchronous programming", "in Node.js"], "error handling", "ENOENT (status code)", "Error type", inheritance}}

Como acessa o disco, `stat` é assíncrono. Usamos a versão de `node:fs/promises`.

Quando o arquivo não existe, `stat` lança um erro com `code` `"ENOENT"`.

{{index "Stats type", "stat function", "isDirectory method"}}

O objeto `stats` informa detalhes como tamanho e ((data de modificação)). Aqui usamos `isDirectory`.

{{index "readdir function"}}

Usamos `readdir` para listar arquivos. Para arquivos normais, criamos um stream com `createReadStream` e usamos `mime` para o tipo.

{{index "Node.js", "file server example", "DELETE method", "rmdir function", "unlink function"}}

O código para `DELETE`:

```{includeCode: ">code/file_server.mjs"}
import {rmdir, unlink} from "node:fs/promises";

methods.DELETE = async function(request) {
  let path = urlPath(request.url);
  let stats;
  try {
    stats = await stat(path);
  } catch (error) {
    if (error.code != "ENOENT") throw error;
    else return {status: 204};
  }
  if (stats.isDirectory()) await rmdir(path);
  else await unlink(path);
  return {status: 204};
};
```

{{index "204 (HTTP status code)", "body (HTTP)"}}

Quando uma ((resposta)) HTTP não tem corpo, usa-se 204 (“no content”).

{{index idempotence, "error response"}}

Excluir um arquivo inexistente retorna sucesso para manter idempotência.

{{index "file server example", "Node.js", "PUT method"}}

Handler de `PUT`:

```{includeCode: ">code/file_server.mjs"}
import {createWriteStream} from "node:fs";

function pipeStream(from, to) {
  return new Promise((resolve, reject) => {
    from.on("error", reject);
    to.on("error", reject);
    to.on("finish", resolve);
    from.pipe(to);
  });
}

methods.PUT = async function(request) {
  let path = urlPath(request.url);
  await pipeStream(request, createWriteStream(path));
  return {status: 204};
};
```

{{index overwriting, "204 (HTTP status code)", "error event", "finish event", "createWriteStream function", "pipe method", stream}}

Se existir, o arquivo é sobrescrito. Usamos `pipe` com um wrapper de promise.

{{index "error event", "finish event"}}

Eventos `"error"` rejeitam a promise; `"finish"` resolve.

{{index download, "file server example", "Node.js"}}

Script completo: [_https://eloquentjavascript.net/code/file_server.mjs_](https://eloquentjavascript.net/code/file_server.mjs).

{{index "body (HTTP)", "curl program", [HTTP, client], [method, HTTP]}}

Teste com `curl`:

```{lang: null}
$ curl http://localhost:8000/file.txt
Arquivo não encontrado
$ curl -X PUT -d CONTENT http://localhost:8000/file.txt
$ curl http://localhost:8000/file.txt
CONTENT
$ curl -X DELETE http://localhost:8000/file.txt
$ curl http://localhost:8000/file.txt
Arquivo não encontrado
```

## Resumo

{{index "Node.js"}}

Node é um sistema simples que permite executar JavaScript fora do browser. Foi projetado para tarefas de rede, mas serve para vários tipos de script. Se você gosta de JavaScript, automatizar tarefas com Node pode ser útil.

O NPM fornece pacotes para quase tudo e permite instalá-los com `npm`. Node inclui módulos como `node:fs` (sistema de arquivos) e `node:http` (servidores HTTP).

Entrada e saída no Node são assíncronas por padrão, exceto quando se usam variantes síncronas como `readFileSync`. O Node começou com callbacks, mas `node:fs/promises` fornece uma interface baseada em promises.

## Exercícios

### Ferramenta de busca

{{index grep, "search problem", "search tool (exercise)"}}

Em sistemas ((Unix)), há uma ferramenta chamada `grep` para buscar rapidamente arquivos por uma ((expressão regular)).

Escreva um script Node que funcione de forma semelhante. O primeiro argumento é uma expressão regular e os demais são arquivos a buscar. Ele deve mostrar os nomes dos arquivos cujo conteúdo corresponde à expressão.

Depois, estenda para que, quando um argumento for um ((diretório)), ele busque em todos os arquivos dentro dele e de seus subdiretórios.

{{index ["asynchronous programming", "in Node.js"], "synchronous programming"}}

Use funções síncronas ou assíncronas como preferir.

{{hint

{{index "RegExp class", "search tool (exercise)"}}

A expressão regular está em `process.argv[2]`. Use `RegExp`.

{{index "readFileSync function"}}

`readFileSync` é mais simples, mas `node:fs/promises` também funciona bem com `async`.

{{index "stat function", "statSync function", "isDirectory method"}}

Use `stat`/`statSync` e `isDirectory`.

{{index "readdir function", "readdirSync function"}}

Percorrer diretórios pode ser recursivo ou com fila. Use `readdir`. Para montar caminhos, use `sep` ou `join`.

hint}}

### Criação de diretório

{{index "file server example", "directory creation (exercise)", "rmdir function"}}

O servidor atual não cria ((diretório))s.

{{index "MKCOL method", "mkdir function"}}

Adicione suporte ao método `MKCOL` usando `mkdir`.

```{hidden: true, includeCode: ">code/file_server.mjs"}
import {mkdir} from "node:fs/promises";

methods.MKCOL = async function(request) {
  let path = urlPath(request.url);
  let stats;
  try {
    stats = await stat(path);
  } catch (error) {
    if (error.code != "ENOENT") throw error;
    await mkdir(path);
    return {status: 204};
  }
  if (stats.isDirectory()) return {status: 204};
  else return {status: 400, body: "Não é um diretório"};
};
```

{{hint

Use o `DELETE` como base. Se não existir, crie com `mkdir`. Se já for diretório, retorne 204. Caso contrário, erro 400.

hint}}

### Um espaço público na web

{{index "public space (exercise)", "file server example", "Content-Type header", website}}

Como o servidor serve qualquer arquivo, você pode usá-lo para hospedar um site.

Crie uma página ((HTML)) simples com um arquivo JavaScript. Coloque-os no diretório do servidor e abra no browser.

Depois, como exercício avançado, construa uma interface para editar o site de dentro dele.

Use um ((formulário)) HTML para editar arquivos via requisições HTTP.

Comece com um único arquivo, depois permita escolher qual editar. Use o fato de que o servidor lista arquivos ao ler um diretório.

{{index overwriting}}

Não trabalhe direto nos arquivos públicos—mantenha uma cópia separada.

{{hint

{{index "file server example", "textarea (HTML tag)", "fetch function", "relative path", "public space (exercise)"}}

Use `<textarea>` para o conteúdo. Use `fetch` com `GET` para carregar.

{{index "form (HTML tag)", "submit event", "PUT method"}}

No envio, faça `PUT` com o conteúdo.

{{index "select (HTML tag)", "option (HTML tag)", "change event"}}

Use `<select>` para listar arquivos. Ao mudar, carregue o arquivo. Ao salvar, use o selecionado.

hint}}