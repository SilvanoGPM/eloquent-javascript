import {readdirSync, readFileSync} from "fs"

process.stdout.write("# Dicas dos Exercícios\n\nAs dicas abaixo podem ajudar quando você ficar travado em um dos exercícios deste livro. Elas não entregam a solução inteira, mas tentam ajudar você a encontrá-la por conta própria.\n\n");

for (let name of readdirSync(".")) {
  if (!/^\d\d.*\.md$/.test(name)) continue

  let file = readFileSync(name, "utf8")
  let title = file.match(/(?:\n|^)# (.*?)\n/)[1], titleWritten = false

  let curSubsection
  let re = /\n### (.*?)\n|\{\{hint\n([^]+?)\nhint\}\}/g, m
  while (m = re.exec(file)) {
    if (m[1]) {
      curSubsection = m[1]
    } else {
      if (!titleWritten) {
        process.stdout.write(`## ${title}\n\n`)
        titleWritten = true
      }
      process.stdout.write(`### ${curSubsection}\n\n${m[2].trim()}\n\n`)
    }
  }
}
