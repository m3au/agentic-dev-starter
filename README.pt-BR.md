# Agentic Dev Starter

Um kit inicial pequeno e feito para iniciantes em **desenvolvimento agêntico**: programar com agentes de IA e criar seus próprios agentes em Python. Tudo aqui funciona com **planos gratuitos**, começando pelo Google Gemini. Não precisa de cartão de crédito para começar.

**Read in English: [README.md](README.md)**

## O que você vai fazer

1. Criar uma chave gratuita da API do Google Gemini (uns 2 minutos).
2. Configurar o Python e manter sua chave fora do git.
3. Rodar `hello_gemini.py`: sua primeira chamada ao Gemini.
4. Rodar `mini_agent.py`: um agente pequeno que usa ferramentas, para você ver como agentes funcionam.
5. Começar a programar com agentes usando ferramentas gratuitas como Gemini CLI, OpenCode, Aider, Cline ou GitHub Copilot Free.
6. Usar a tabela para encontrar outras fontes de tokens gratuitos.

Você precisa de um computador (Windows, macOS ou Linux), uma conta Google e uns 30 minutos.

---

## 1. Crie uma chave gratuita da API do Google Gemini

1. Abra o [Google AI Studio: chaves de API](https://aistudio.google.com/apikey) e entre com sua conta Google.
2. Aceite os termos, se for pedido. Para novos usuários, o AI Studio cria um projeto e uma chave de API automaticamente.
3. Se não aparecer nenhuma chave, clique em **Create API key**.
4. Copie a chave e guarde em um lugar seguro, como uma senha. Você vai colá-la em um arquivo `.env` no passo 2.

O plano gratuito oferece tokens de entrada e saída grátis em vários modelos, com limites por minuto e por dia. Você pode ver seus próprios limites no AI Studio. Não ative o faturamento a menos que decida pagar. Detalhes: [preços](https://aistudio.google.com/docs/pricing) e [limites](https://aistudio.google.com/docs/rate-limits).

> No plano gratuito, o Google pode usar seus prompts para melhorar os produtos dele. Não cole senhas, documentos privados ou dados pessoais de outras pessoas em prompts do plano gratuito.

## 2. Configure o Python

Instale antes, se ainda não tiver:

- **Python 3.11 ou mais novo**: [python.org/downloads](https://www.python.org/downloads/). No Windows, marque "Add python.exe to PATH" no instalador.
- **Git**: [git-scm.com/downloads](https://git-scm.com/downloads).
- Um editor de código como o [VS Code](https://code.visualstudio.com/) (opcional, mas ajuda).

Depois baixe este repositório e instale as dependências.

**macOS / Linux**

```bash
git clone https://github.com/m3au/agentic-dev-starter.git
cd agentic-dev-starter
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/m3au/agentic-dev-starter.git
cd agentic-dev-starter
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Agora abra o arquivo `.env` no editor e troque `your-key-here` pela sua chave do Gemini:

```
GEMINI_API_KEY=cole-sua-chave-aqui
```

**Mantenha sua chave fora do git.** O arquivo `.env` está listado no `.gitignore`, então o git o ignora. Nunca cole sua chave em código, prints ou conversas. Se uma chave vazar, apague-a no AI Studio e crie outra.

## 3. Faça sua primeira chamada ao Gemini

```bash
python hello_gemini.py
python hello_gemini.py "Explique o que é uma API em duas frases."
```

O script lê sua chave do `.env`, envia seu prompt ao modelo gratuito `gemini-helium` e mostra a resposta. Para testar outro modelo gratuito, defina `GEMINI_MODEL` no `.env`, por exemplo `GEMINI_MODEL=gemini-3.8-flash`.

## 4. Rode um agente pequeno

```bash
python mini_agent.py
```

Experimente tarefas como:

- `Crie o arquivo hello.txt dizendo oi para o mundo.`
- `Quais arquivos existem? O que tem dentro de hello.txt?`
- `Crie um arquivo chamado hoje.txt com a data e a hora atuais.`

O agente consegue listar, ler e escrever arquivos, mas só dentro da pasta `workspace/`, e pergunta antes de sobrescrever um arquivo.

O que acontece por dentro é o coração de todo agente:

1. Sua tarefa e a lista de ferramentas vão para o modelo.
2. O modelo responde pedindo para chamar uma ferramenta, por exemplo `write_file(...)`.
3. Seu código Python executa essa função e devolve o resultado.
4. O ciclo se repete até o modelo responder com texto normal.

O script mostra cada chamada de ferramenta, então você acompanha o ciclo. Leia o [`mini_agent.py`](mini_agent.py): é curto e comentado.

## 5. Comece a programar com agentes usando planos gratuitos

Ferramentas de programação agêntica leem seu projeto, editam arquivos e executam comandos para você, pedindo confirmação antes de passos arriscados. Escolha uma:

### Gemini CLI (gratuito com sua conta Google)

O agente de programação de código aberto do Google para o terminal. Conectado com uma conta Google pessoal, inclui até 1.000 requisições de modelo por dia grátis ([cotas](https://geminicli.com/docs/resources/quota-and-pricing/)).

1. Instale o [Node.js 20 ou mais novo](https://nodejs.org/).
2. Instale e inicie:

```bash
npm install -g @google/gemini-cli
cd agentic-dev-starter
gemini
```

3. Escolha **Login with Google** e entre com sua conta Google pessoal.

Mais informações: [guia de instalação](https://geminicli.com/docs/get-started/installation/) e [código-fonte](https://github.com/google-gemini/gemini-cli).

### OpenCode (código aberto, com modelos gratuitos)

Um agente de programação de código aberto para terminal, desktop ou web. Oferece vários modelos gratuitos por tempo limitado ([modelos](https://opencode.ai/docs/console/models/)).

```bash
curl -fsSL https://opencode.ai/v2/install | bash    # macOS / Linux
npm install -g @opencode/cli                        # ou via npm
opencode
```

Depois escolha um modelo marcado como "Free". Alguns modelos gratuitos podem guardar ou usar seus prompts para melhorar o modelo, então confira as notas de privacidade nessa página. Opções de instalação: [opencode.ai/docs](https://opencode.ai/docs/).

### Aider (código aberto, usa sua chave do Gemini)

Um parceiro de programação no terminal que edita arquivos em um repositório git.

```bash
python -m pip install aider-install
aider-install
cd agentic-dev-starter
aider --model gemini/gemini-helium
```

O Aider lê `GEMINI_API_KEY` do ambiente ou do `.env`. Veja [Aider + Gemini](https://aider.chat/docs/llms/gemini.html) e o [guia de instalação](https://aider.chat/docs/install.html).

### Cline (extensão do VS Code, usa sua própria chave)

Um agente dentro do VS Code. Instale a extensão **Cline**, abra as configurações dela, escolha Google Gemini como provedor e cole sua chave do Gemini. Veja [instalação do Cline](https://docs.cline.bot/getting-started/installing-cline).

### GitHub Copilot Free (dentro do editor)

O plano gratuito do GitHub inclui uma cota mensal de créditos de IA e até 2.000 sugestões de código por mês, com seleção automática de modelo ([planos](https://docs.github.com/en/copilot/get-started/plans)). Ative na sua conta do GitHub ([planos do Copilot](https://github.com/features/copilot/plans)) e instale a extensão GitHub Copilot no VS Code.

## 6. Tabela de fontes de tokens gratuitos

Verificado em 25 de dezembro de 2026. Planos gratuitos mudam com frequência, então confira a página de cada provedor para ver os limites atuais.

| Provedor | O que é grátis | Cadastro | Melhor para |
| --- | --- | --- | --- |
| **Google AI Studio (API do Gemini)** | Tokens de entrada e saída grátis em modelos como `gemini-helium`, `gemini-3.8-flash` e `gemini-3.5-flash-lite`, dentro dos limites | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | Primeiras chamadas de API e agentes em Python (este repositório) |
| **Gemini CLI** | Até 1.000 requisições/dia com conta Google pessoal, ou 250/dia com uma chave gratuita da API do Gemini | [geminicli.com](https://geminicli.com/docs/resources/quota-and-pricing/) | Programação agêntica no terminal |
| **OpenCode** | Vários modelos gratuitos por tempo limitado, dentro do OpenCode | [opencode.ai](https://opencode.ai/docs/console/models/) | Testar diferentes modelos abertos para programar |
| **GitHub Copilot Free** | Cota mensal de créditos de IA, até 2.000 sugestões/mês | [github.com/features/copilot/plans](https://github.com/features/copilot/plans) | Ajuda de IA dentro do VS Code |
| **Groq** | Plano gratuito com limites de uso, modelos abertos muito rápidos | [console.groq.com/keys](https://console.groq.com/keys) | Respostas rápidas, experimentar modelos abertos |
| **OpenRouter** | Modelos com ID terminando em `:free`: 50 requisições/dia e 20/minuto sem créditos comprados | [openrouter.ai](https://openrouter.ai/models?q=free) | Uma chave para muitos modelos |
| **Cloudflare Workers AI** | 10.000 Neurons por dia | [developers.cloudflare.com](https://developers.cloudflare.com/workers-ai/platform/pricing/) | Modelos abertos pequenos via API |
| **Plano gratuito da Mistral** | Acesso gratuito limitado ao Vibe, incluindo o Vibe para código no terminal | [mistral.ai/pricing](https://mistral.ai/pricing/) | Outro assistente de código gratuito para comparar |

Observações:

- O **GitHub Models** foi descontinuado em 30 de julho de 2026, então tutoriais antigos que o mencionam não funcionam mais.
- A **Cerebras** hoje oferece um crédito de teste de US$ 5 que expira em 30 dias e pede um meio de pagamento, não um plano gratuito permanente.

## Problemas comuns

- `GEMINI_API_KEY is not set`: confira se o `.env` está na mesma pasta do script e contém sua chave.
- `401 UNAUTHENTICATED` logo depois de criar a chave: chaves novas podem levar cerca de um minuto para ativar. Espere e tente de novo.
- `429 RESOURCE_EXHAUSTED`: você atingiu um limite do plano gratuito. Espere um minuto (os limites diários zeram à meia-noite no horário do Pacífico) ou troque `GEMINI_MODEL` por outro modelo gratuito.
- `python` não encontrado no Windows: tente `py`.
- Modelo não encontrado: o nome do modelo pode ter mudado. Veja a [lista de modelos](https://aistudio.google.com/docs/models) e defina `GEMINI_MODEL`.

## Próximos passos

- Adicione sua própria ferramenta ao `mini_agent.py`, por exemplo uma calculadora ou um contador de palavras.
- Peça ao Gemini CLI ou ao OpenCode para explicar este repositório e depois para adicionar uma funcionalidade.
- Aprenda como o git funciona para poder desfazer mudanças feitas por um agente: [básico do Git](https://docs.github.com/en/get-started/git-basics/set-up-git).

## Licença

[MIT](LICENSE)
