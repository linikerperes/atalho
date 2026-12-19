# Atalho · 1.0.0

**Uma resposta direta para perguntas simples. Uma recomendação conferida quando há uma escolha.** A Atalho funciona em português do Brasil e adapta o nível de detalhe à tarefa.

**[Baixar Atalho em ZIP](https://github.com/linikerperes/atalho/raw/refs/heads/main/pacotes/atalho.zip)** · [Ler a skill](skills/atalho/SKILL.md) · [Ver exemplos](#como-usar) · [Usar por padrão](#uso-automático)

> **Você** — Preciso de 26 unidades. A cobra R$ 91 por unidade entregue. B cobra R$ 86 por unidade mais R$ 120 de frete. Qual compensa?
>
> **Atalho** — Escolha B. O total é R$ 2.356 contra R$ 2.366 em A. Você economiza R$ 10. Com 24 unidades, há empate.

A Atalho combina a comparação de alternativas da [Arena de Ideias](https://github.com/linikerperes/arena-de-ideias) com a conferência da [Perfeito](https://github.com/linikerperes/perfeito). Funciona sozinha, em uma análise, sem torneios, agentes adicionais ou ferramentas específicas.

## Instalar

| Aplicativo | Instalação | Como chamar |
|---|---|---|
| ChatGPT | [Importar ZIP](#chatgpt) | Digite `@` e selecione **atalho** |
| Codex no terminal ou no editor | [Copiar a pasta](#codex) | `$atalho` |
| Claude pelo navegador | [Importar ZIP](#claude) | Peça “Use a habilidade Atalho para…” |
| Claude Code | [Sincronizar ou instalar localmente](#claude-code) | `/atalho` na instalação local |

O [pacote da skill](pacotes/atalho.zip?raw=1) tem dois arquivos, `atalho/SKILL.md` e `atalho/agents/openai.yaml`. Não contém programas, histórico de conversa ou preferências de uma conta. Se baixar o projeto inteiro pelo botão **Code → Download ZIP**, extraia o projeto e use o arquivo interno `pacotes/atalho.zip`.

## Instalação passo a passo

### ChatGPT

1. Baixe [atalho.zip](pacotes/atalho.zip?raw=1) e mantenha o arquivo compactado.
2. Na conta em que deseja usar a skill, abra [Habilidades do ChatGPT](https://chatgpt.com/skills). Também é possível chegar por **Plugins → Habilidades**.
3. Procure **Atalho** em **Instaladas**. Se já aparecer, confira a versão no arquivo principal e pule para o passo 6.
4. Selecione **Adicionar habilidade → Carregar do seu computador** e escolha o ZIP.
5. Aguarde a análise. Se aparecer um pedido de revisão, leia os detalhes. Confirme que **Atalho** aparece em **Instaladas**.
6. Abra uma conversa nova, digite `@` e **selecione Atalho na lista**. Envie o [teste rápido](#teste-rápido).

Se a opção de envio não aparecer, verifique a disponibilidade para sua conta e as políticas do espaço de trabalho. [Ajuda oficial do ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

### Codex

Para usar em vários projetos com o Codex CLI ou a extensão do editor, instale na pasta do usuário.

1. Baixe [atalho.zip](pacotes/atalho.zip?raw=1) e extraia o arquivo.
2. Localize a pasta **atalho** que contém diretamente `SKILL.md` e a pasta `agents`.
3. Abra a pasta de skills abaixo. Se ela não existir, crie-a.
4. Copie a pasta **atalho** inteira para esse destino. Se já houver uma cópia, consulte [Como atualizar](#como-atualizar).
5. Em uma sessão nova do Codex, digite `/skills` ou `$` e procure **Atalho**. Chame com `$atalho` seguido do pedido.

| Sistema | Cole a pasta dentro de |
|---|---|
| macOS ou Linux | `~/.agents/skills/` |
| Windows | `%USERPROFILE%\.agents\skills` |

Para limitar o uso a um único projeto, use `.agents/skills/atalho/` na raiz dele. Evite instalar a mesma skill nos dois locais. [Documentação oficial do Codex](https://learn.chatgpt.com/docs/build-skills).

### Claude

1. Baixe [atalho.zip](pacotes/atalho.zip?raw=1) e mantenha o arquivo compactado.
2. Em **Configurações → Recursos**, confira se a criação e edição de arquivos está habilitada. O recurso também pode aparecer como “Execução de código e criação de arquivos”.
3. Abra [Plugins do Claude](https://claude.ai/plugins). Selecione **Adicionar → Fazer upload do plugin**.
4. Escolha o ZIP da skill e confira se **Atalho** aparece habilitada em **Seus plugins**.
5. Abra um chat novo e peça “Use a habilidade Atalho para revisar esta entrega”. Acrescente a tarefa e os anexos necessários.

**Se a barra lateral mostrar Personalizar**, use **Personalizar → Habilidades → + → Criar habilidade → Fazer upload de uma habilidade**. Em contas de equipe, algumas opções dependem do administrador. [Ajuda oficial do Claude](https://support.claude.com/pt/articles/12512180-usar-habilidades-no-claude).

### Claude Code

1. Se você já importou a Atalho no Claude, abra `/skills` no Claude Code com a mesma conta. A sincronização no terminal requer Claude Code 2.1.273 ou posterior. Se ela aparecer, use o comando mostrado no menu e pule a instalação local.
2. Para instalar localmente, baixe [atalho.zip](pacotes/atalho.zip?raw=1), extraia-o e encontre a pasta com `SKILL.md`.
3. Copie a pasta **atalho** para `~/.claude/skills/` no macOS ou Linux, ou `%USERPROFILE%\.claude\skills` no Windows. Se necessário, crie o diretório.
4. Em uma sessão nova, digite `/atalho` seguido da tarefa. Se o nome estiver duplicado, confira a origem em `/skills`.

Para um único projeto, copie a pasta para `.claude/skills/atalho/` na raiz do projeto. [Documentação oficial do Claude Code](https://code.claude.com/docs/en/skills).

### Dicas para encontrar a pasta

- **Mac** — No Finder, pressione **Command + Shift + G** e cole o caminho da pasta.
- **Windows** — No Explorador de Arquivos, cole o caminho com `%USERPROFILE%` na barra de endereço.
- **Linux** — A pasta do usuário é representada por `~`. Habilite a exibição de pastas ocultas se necessário.
- **WSL** — Se o assistente roda dentro do Linux, use as pastas do usuário desse ambiente.

No destino, confira se o caminho termina em `atalho/SKILL.md`. Um nível duplicado, como `atalho/atalho/SKILL.md`, pode impedir a descoberta.

### Instalação opcional por terminal

Para usar o [gerenciador local](gerenciar.py), você precisa de Git e Python 3.9 ou superior. Revise o código antes de executar. Ele usa a biblioteca padrão, verifica os arquivos e preserva instalações diferentes da nova versão.

Clone o projeto uma vez. Se já baixou o projeto completo, abra o terminal na pasta onde está `gerenciar.py` e pule este bloco.

```sh
git clone https://github.com/linikerperes/atalho.git
cd atalho
```

Escolha a linha desejada. A instalação local no Codex ou no Claude Code vale para esse computador.

| Objetivo | macOS e Linux | Windows com Python Launcher |
|---|---|---|
| Verificar os arquivos | `python3 gerenciar.py verificar` | `py -3 gerenciar.py verificar` |
| Instalar no Codex | `python3 gerenciar.py instalar codex` | `py -3 gerenciar.py instalar codex` |
| Instalar no Claude Code | `python3 gerenciar.py instalar claude` | `py -3 gerenciar.py instalar claude` |
| Gerar o ZIP a partir do código local | `python3 gerenciar.py empacotar` | `py -3 gerenciar.py empacotar` |

O último comando grava `dist/atalho.zip`. Se ele já existir, escolha outro nome com `empacotar --saida dist/atalho-novo.zip`.

## Como usar

Escolha a skill no aplicativo e escreva o pedido normalmente. Dê os dados que importam. Não é preciso colar as instruções a cada pergunta.

| Pedido | O que esperar |
|---|---|
| Quanto é 12% de R$ 850? | R$ 102,00. |
| Paguei R$ 90 e vendi por R$ 120. Minha margem é 33%? | Correção da premissa e uma explicação curta sobre os dois percentuais. |
| Reescreva este aviso em duas frases. Entregue só o texto. | O aviso pronto para copiar, sem introdução ou resumo. |
| Qual das duas propostas compensa se o prazo mudar? | Recomendação, motivo principal e condição que pode inverter a escolha. |
| Como resolvo esse problema sem desmontar o aparelho? | Primeiro passo simples, reversível e com uma forma de conferir o resultado. |

Em geral, a resposta ocupa uma a cinco linhas. Pedidos detalhados e decisões de maior risco podem exigir mais contexto. Pesquisas e testes dependem dos recursos do aplicativo.

### Uso automático

A descrição da Atalho inclui perguntas simples, decisões e tarefas cotidianas. O aplicativo decide quando carregar uma skill. Para reforçar a preferência no ChatGPT, abra **Configurações → Personalização → Instruções personalizadas** e acrescente o texto abaixo ao fim das suas regras atuais.

> Use a habilidade Atalho por padrão nas perguntas do dia a dia, inclusive nas simples. Comece pela resposta, compare opções quando houver uma escolha e confira o resultado. Respeite o formato e qualquer outra habilidade que eu pedir.

A instalação não altera as instruções personalizadas. Essa preferência é opcional e não garante a ativação em todas as mensagens. Para pedir a skill diretamente, selecione-a na lista do aplicativo.

### Quando escolher outra skill

- **Atalho** resolve perguntas práticas e comparações do dia a dia.
- **Perfeito** confere entregas complexas, arquivos e testes mais extensos.
- **Arena de Ideias** organiza uma competição de propostas para decisões mais difíceis.

As duas últimas são opcionais. Para usá-las, instale cada uma separadamente e solicite-a pelo nome.

## Teste rápido

Em uma conversa nova, selecione a Atalho e envie este pedido.

> Comprei por R$ 90 e vendi por R$ 120. Minha margem foi de 33%, certo? Use só estes valores.

**Resposta esperada** — A margem bruta foi de **25%**. Os R$ 30 de lucro divididos pelo preço de venda dão 25%. Os 33,33% representam o acréscimo sobre o custo.

Para testar outras situações, veja os [sete exemplos de verificação](testes/casos.md). A resposta por si só não comprova a ativação automática. Confira o indicador de skill se o aplicativo exibir um.

## Como atualizar

1. Confira o número da versão no [arquivo principal](skills/atalho/SKILL.md). A edição atual é **1.0.0**.
2. Se instalou localmente, preserve a pasta anterior fora do diretório de skills. Baixe o pacote atual e repita a instalação. Se clonou este projeto, execute `git pull --ff-only` antes de rodar o gerenciador novamente.
3. No ChatGPT ou no Claude, confira se já existe uma cópia e guarde as suas alterações antes de substituir a versão.
4. Repita o [teste rápido](#teste-rápido) em uma conversa nova.

## Verificação do pacote

O gerenciador local é opcional. Quem mantém a distribuição pode executar `python3 -m unittest discover -s testes -v` ou `py -3 -m unittest discover -s testes -v`. Esses testes verificam a estrutura, o conteúdo do ZIP, a reinstalação e a preservação de alterações locais. Não fazem chamadas a modelos.

Antes de publicar uma atualização, gere o pacote com `python3 gerenciar.py empacotar`, confira o conteúdo e atualize `pacotes/atalho.zip`. O ZIP deve corresponder à pasta `skills/atalho`.
