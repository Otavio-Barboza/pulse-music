# Pulse Music 🎵

**Um reprodutor de música para Windows que integra reprodução de áudio, organização de bibliotecas musicais e informações complementares sobre as músicas.**

O Pulse Music é um projeto desenvolvido como Trabalho de Conclusão de Curso (TCC) no curso Técnico em Informática do Instituto Federal do Paraná (IFPR) — Campus Jacarezinho, finalizado no ano de 2026.

A aplicação foi desenvolvida com o objetivo de oferecer uma experiência de reprodução musical integrada ao gerenciamento e à apresentação de informações musicais, utilizando metadados dos próprios arquivos de áudio e dados complementares obtidos por meio de APIs.

O projeto foi disponibilizado publicamente com seu código-fonte aberto e uma versão executável para utilização no Windows.

---

## 🎓 Contexto acadêmico

O Pulse Music é resultado de um processo de desenvolvimento iniciado com um reprodutor básico de arquivos de áudio em Python e ampliado progressivamente por meio de diferentes trabalhos acadêmicos.

Ao longo desse processo, foram desenvolvidos e aprimorados algoritmos de filtragem textual, identificação musical, manipulação de metadados, integração com APIs e gerenciamento de informações.

A versão final consolidou esses estudos em uma aplicação desktop funcional, reunindo reprodução musical e funcionalidades complementares em um único ambiente.

**Instituição:** Instituto Federal do Paraná — IFPR  
**Campus:** Jacarezinho  
**Curso:** Técnico em Informática  
**Ano:** 2026

---

## 📄 Licença e finalidade

O Pulse Music foi desenvolvido como um projeto acadêmico, sem finalidade comercial, no contexto do Trabalho de Conclusão de Curso do autor.

Sua disponibilização pública tem como finalidade permitir que outras pessoas conheçam, testem e consultem o projeto e seu código-fonte.

O projeto utiliza recursos e serviços de terceiros, incluindo bibliotecas, APIs e fontes externas de informações musicais. Os respectivos direitos e condições de utilização desses recursos permanecem vinculados aos seus responsáveis.

---

## ✨ Funcionalidades

### 🎧 Reprodução musical
- Reprodução de arquivos de áudio locais.
- Organização e acesso às músicas por meio da biblioteca musical.
- Integração da reprodução com as demais funcionalidades da aplicação.

### 📚 Gerenciamento musical
- Criação, edição e exclusão de playlists.
- Gerenciamento de artistas e álbuns.
- Organização de músicas favoritas.
- Pesquisa de músicas.
- Acesso às músicas por meio de suas respectivas playlists.

### 🎼 Informações complementares
- Identificação de títulos e artistas.
- Recuperação de informações sobre álbuns.
- Obtenção de imagens de artistas e álbuns.
- Extração de capas diretamente dos metadados dos arquivos de áudio.
- Exibição de letras musicais.
- Tradução de letras.

### ⚙️ Configurações e contas
- Gerenciamento de contas locais de usuário.
- Adição e alteração de contas.
- Edição de informações da conta.
- Configurações gerais da aplicação.
- Acesso às informações sobre o Pulse Music e ao suporte.

---

## 🛠️ Tecnologias utilizadas

O desenvolvimento foi realizado utilizando Python tanto no back-end quanto na integração dos diferentes componentes da aplicação.

| Tecnologia / Biblioteca | Aplicação |
|---|---|
| Python | Linguagem principal do projeto |
| Flet | Desenvolvimento da interface gráfica |
| Flutter | Base de renderização utilizada pelo Flet |
| Pyglet | Reprodução de áudio |
| Mutagen | Extração e manipulação de metadados musicais |
| Regex (`re`) | Filtragem e normalização de informações textuais |
| LyricsGenius | Auxílio na obtenção de letras musicais |
| Deep Translator | Tradução de letras musicais |
| Deezer API | Obtenção e validação de informações musicais |
| Genius | Fonte utilizada para obtenção de letras musicais |
| JSON | Armazenamento e organização de dados locais |
| Named Pipes | Comunicação entre processos da aplicação |

---

## 🧠 Processamento e gerenciamento de metadados

Uma das principais características do Pulse Music é o algoritmo responsável pela identificação, filtragem, classificação e enriquecimento das informações musicais.

Esse algoritmo foi desenvolvido e aprimorado ao longo de diferentes trabalhos acadêmicos, até sua integração à aplicação final.

Seu funcionamento é estruturado em um modelo de **pipeline**, dividindo o processamento em etapas independentes.

### Etapas do processamento

1. **Identificação e filtragem textual:** análise dos nomes dos arquivos, removendo caracteres, emojis, expressões promocionais e outros elementos desnecessários.
2. **Separação das informações:** identificação e separação dos títulos das músicas e respectivos artistas.
3. **Validação e enriquecimento:** utilização da API da Deezer para auxiliar na identificação de artistas quando a filtragem inicial não apresenta resultados suficientes.
4. **Extração de metadados:** recuperação de informações incorporadas aos arquivos de áudio, incluindo capas musicais.
5. **Obtenção de informações complementares:** pesquisa de imagens de artistas, álbuns e demais informações relacionadas às músicas.
6. **Armazenamento:** organização dos dados obtidos para utilização posterior pela aplicação.

A estruturação em pipeline permite separar responsabilidades, facilitar a manutenção e melhorar o controle sobre os dados processados.

### Armazenamento e otimização

Para evitar que todas as informações precisassem ser processadas novamente a cada inicialização, foram implementados mecanismos de armazenamento local.

Os arquivos JSON são utilizados para organizar informações musicais, álbuns, letras e configurações da aplicação.

Além disso, determinadas informações musicais são gravadas diretamente nos arquivos de áudio como novos metadados, facilitando sua recuperação em utilizações posteriores.

As imagens obtidas também são organizadas em diretórios próprios.

Essa abordagem contribui para reduzir requisições repetitivas, agilizar o carregamento das informações e diminuir o tempo de processamento.

---

## 🏗️ Arquitetura e comunicação entre processos

O Pulse Music utiliza serviços auxiliares independentes para separar determinadas operações do fluxo principal da aplicação.

A comunicação entre o aplicativo principal e esses serviços é realizada por meio de **Named Pipes**, permitindo a troca de informações entre processos executáveis.

### Serviço de áudio

O serviço `audio-main.exe` é responsável pelo processamento de reprodução musical.

Ao receber uma solicitação do aplicativo principal, o serviço executa a operação de áudio de maneira independente.

Essa separação foi adotada para reduzir possíveis interferências entre a interface gráfica e a reprodução musical, contribuindo para maior estabilidade durante a utilização.

### Serviço de informações

O serviço `information-main.exe` é responsável pelo gerenciamento de informações e credenciais utilizadas em determinados recursos da aplicação.

As credenciais são mantidas nesse serviço auxiliar, reduzindo sua exposição direta nos arquivos e no código da aplicação principal.

O aplicativo realiza as solicitações necessárias por meio da comunicação entre processos.

---

## 📝 Letras musicais e tradução

O Pulse Music possui uma funcionalidade de identificação e exibição de letras musicais.

A aplicação utiliza informações de identificação da música, principalmente título e artista, para realizar consultas à fonte externa utilizada no projeto.

Quando uma letra é obtida, seu conteúdo é armazenado localmente em arquivos JSON, permitindo que seja recuperado posteriormente sem a necessidade de repetir a consulta.

As letras são apresentadas diretamente na interface da aplicação, junto às informações da música correspondente.

A aplicação também disponibiliza um recurso de tradução, permitindo apresentar o conteúdo em outro idioma.

**Observação:** as letras são conteúdos de terceiros. O Pulse Music não reivindica sua autoria. Essa funcionalidade foi desenvolvida e mantida no contexto acadêmico do projeto. A aplicação não oferece uma funcionalidade própria de exportação ou download das letras.

---

## 📊 Avaliação de usabilidade

Durante o desenvolvimento do Pulse Music, foi realizada uma avaliação inicial da usabilidade percebida utilizando o método **System Usability Scale (SUS)**.

A avaliação contou com a participação de 11 alunos do último ano do Ensino Médio, que puderam utilizar as funcionalidades da aplicação e, posteriormente, responder a um questionário composto por 10 questões do instrumento SUS e uma questão aberta opcional.

<!-- <details> -->
<summary><strong>Resultados obtidos</strong></summary>

| Indicador | Resultado |
|---|---:|
| Participantes | 11 |
| Menor pontuação individual | 82,5 |
| Maior pontuação individual | 97,5 |
| Pontuação média geral | **91,36** |
| Classificação geral | Melhor imaginável |

A pontuação média de 91,36 pontos enquadrou-se na classificação "melhor imaginável" utilizada no estudo.

Os resultados indicaram uma percepção favorável dos participantes em relação à usabilidade e à experiência de utilização do Pulse Music.

<!-- </details> -->



<!-- --- -->

<!-- ## 💻 Código-fonte

O código-fonte do Pulse Music está disponível publicamente no GitHub.

[**Acessar repositório — Otavio-Barboza/pulse-music**](https://github.com/Otavio-Barboza/pulse-music)

O repositório permite consultar a implementação, a organização dos arquivos e os recursos utilizados durante o desenvolvimento. -->

---

## 🔮 Trabalhos futuros

Embora os objetivos inicialmente estabelecidos tenham sido alcançados, o desenvolvimento do Pulse Music apresenta possibilidades de continuidade.

Entre as perspectivas identificadas no trabalho acadêmico, destacam-se:

- Ampliação dos recursos online associados às contas de usuário.
- Possibilidade de acessar informações complementares de maneira online.
- Compartilhamento de playlists entre diferentes usuários.
- Aprimoramento e manutenção das funcionalidades existentes.

---

## 🚀 Download

O Pulse Music possui uma versão executável disponibilizada para utilização no Windows.

Acesse a seção de releases do repositório para consultar e obter a versão disponibilizada:

[**Baixar Pulse Music — Releases**](https://github.com/Otavio-Barboza/pulse-music/releases/tag/v1)