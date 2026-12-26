# Contraste Acessível

![Capa do projeto Contraste Acessível](assets/capa.png)

![Testes](https://github.com/vitor-muniz-design/contraste-acessivel/actions/workflows/testes.yml/badge.svg)

Eu fiz este projeto para juntar duas coisas que estou estudando ao mesmo tempo: programação e design de interfaces.

A ideia é simples. Você informa a cor do texto e a cor do fundo, e o programa calcula a razão de contraste entre elas. Depois, ele mostra se essa combinação atende aos critérios AA e AAA das diretrizes WCAG 2.1.

Eu quis começar por um problema pequeno, mas real. Quando estou desenhando uma tela, escolher uma cor bonita não basta. A pessoa precisa conseguir ler o conteúdo com conforto, inclusive quem tem baixa visão ou dificuldade para diferenciar determinadas cores.

## Como usar

Execute o programa no terminal:

```bash
python contraste.py
```

Depois informe as cores em hexadecimal:

```text
Cor do texto (ex.: #111111): #111111
Cor do fundo (ex.: #FFFFFF): #FFFFFF
```

O resultado será parecido com este:

```text
Contraste: 18.88:1
Texto normal AA: aprovado
Texto grande AA: aprovado
Texto normal AAA: aprovado
```

## Critérios avaliados

- **Texto normal, nível AA:** contraste mínimo de 4.5:1
- **Texto grande, nível AA:** contraste mínimo de 3:1
- **Texto normal, nível AAA:** contraste mínimo de 7:1

## Como o cálculo funciona

O programa converte as cores de hexadecimal para RGB, calcula a luminância relativa de cada uma e aplica a fórmula de contraste da WCAG 2.1.

A parte mais interessante para mim foi perceber que acessibilidade também é matemática. Não é só uma questão de gosto ou de deixar a tela bonita. Existe uma forma objetiva de verificar se uma escolha visual funciona para mais pessoas.

## Estrutura do projeto

```text
contraste-acessivel/
├── contraste.py
├── test_contraste.py
├── README.md
└── .gitignore
```

- `contraste.py` contém a lógica principal e a interface de terminal.
- `test_contraste.py` contém os testes das funções principais.

## Testes

Os testes foram escritos com `pytest`:

```bash
python -m pytest
```

Eles verificam a conversão de cores curtas, o contraste máximo entre preto e branco e a avaliação de uma combinação aprovada.

## O que aprendi

Neste projeto eu pratiquei:

- funções pequenas e separadas por responsabilidade;
- conversão de cores entre formatos;
- validação de entrada;
- escrita de testes;
- documentação de um projeto desde o começo;
- critérios de acessibilidade aplicados a interfaces.

## Próximos passos

Quero evoluir este projeto aos poucos. Algumas ideias para as próximas versões:

- sugerir uma cor próxima quando a combinação for reprovada;
- testar uma paleta inteira de uma vez;
- criar uma interface visual simples;
- exportar o resultado em um relatório.

---

Projeto de estudo de Vitor Muniz, estudante de Engenharia de Software em transição para o Design, com foco em design gráfico, UI/UX e acessibilidade.

## English summary

A small Python project that checks color contrast against WCAG 2.1 AA and AAA criteria.

