# Atividade Prática: Processamento de Linguagem Natural (PLN) e Visão Computacional

Este repositório contém a resolução da Atividade Prática desenvolvida para a disciplina de **Inteligência Artificial** no curso de **Engenharia de Software** da **UNDB**. 

O objetivo do projeto é demonstrar a aplicação prática de conceitos teóricos fundamentais em duas grandes áreas da IA: Processamento de Linguagem Natural (NLP) e Visão Computacional (CV), utilizando pipelines robustos, modulares e interativos construídos em Python.

---
## 👨‍💻 Informações do Projeto
* **Aluno / Desenvolvedor:** Matheus Rhazek
* **Instituição:** Unidade de Ensino Superior Dom Bosco (UNDB)
* **Professor Orientador:** Prof. Me. Wesleson Souza Silva
* **Linguagem Principal:** Python 3.x

---

## 🛠️ Pré-requisitos e Instalação

Antes de executar qualquer um dos algoritmos, certifique-se de ter o Python instalado em seu ambiente e instale as dependências necessárias listadas abaixo.

### 1. Clonar o Repositório

```bash
git clone [https://github.com/Rhazek/Atividade1-IA-PLN-e-VisaoComputacional.git](https://github.com/Rhazek/Atividade1-IA-PLN-e-VisaoComputacional.git)
cd Atividade1-IA-PLN-e-VisaoComputacional
````

### 2. Instalar Dependências

Abra o seu terminal (como o Git Bash ou o terminal integrado do VS Code) e execute o comando abaixo para instalar as bibliotecas oficiais via `pip`:

Bash

```
pip install opencv-python nltk matplotlib numpy
```

---

## 👁️ 1. Pipeline de Visão Computacional (`cv.py`)

Este algoritmo resolve um problema clássico do mundo real na digitalização e análise de documentos: **iluminação irregular e projeção de sombras**. O script processa uma imagem de entrada (por exemplo, uma foto tirada por dispositivo móvel), tratando os ruídos até alcançar uma binarização perfeita do texto/objeto.

### 🔹 Técnicas Aplicadas e Justificativas

|**Etapa**|**Técnica OpenCV**|**Por que foi usada?**|
|---|---|---|
|**1**|**Leitura e Conversão RGB**|Carrega a imagem original do disco. Como o OpenCV utiliza o padrão BGR por padrão, convertemos para RGB para garantir fidelidade cromática na exibição com o Matplotlib.|
|**2**|**Conversão para Tons de Cinza**|Reduz a dimensionalidade da imagem de 3 canais de cor (RGB) para apenas 1 canal de intensidade luminosa. Essencial para simplificar o cálculo matemático das etapas seguintes.|
|**3**|**Suavização por Filtro Gaussiano**|Aplica uma convolução matemática usando uma matriz (kernel) $11 \times 11$. Esta suavização reduz ruídos de alta frequência do sensor da câmera e imperfeições sutis na textura do papel.|
|**4**|**Limiarização Global (Método de Otsu)**|Calcula de forma automática um único limiar de corte para a imagem inteira baseado no histograma. Serve para **evidenciar o problema**: em imagens com sombras reais, o Otsu falha por não conseguir diferenciar o fundo escurecido pelo sombreamento do objeto real.|
|**5**|**Limiarização Adaptativa Gaussiana**|**A solução definitiva.** Em vez de uma linha de corte única, calcula um limiar específico para cada sub-região (bloco de $81 \times 81$ pixels) subtraindo uma constante de ajuste ($C=15$). Isso anula completamente o efeito de sombras e isola apenas as linhas fortes do documento.|

### 🚀 Como Executar

1. Certifique-se de ter uma imagem na mesma pasta do script chamada `imagem.jpg` (ou com o nome definido na variável `img_path`, como `bono.jpeg` ou `bono2.jpeg`).
    
2. Execute o arquivo no terminal do VS Code:
    
```
python cv.py
```

### 📊 Resultados Esperados

O algoritmo gera um painel comparativo detalhado com 5 quadrantes através do `matplotlib`. O grande destaque visual é o contraste entre o **Quadro 4 (Falha do Otsu devido à sombra)** e o **Quadro 5 (Sucesso do Limiar Adaptativo limpo e nítido)**.

<img width="1531" height="948" alt="image" src="https://github.com/user-attachments/assets/06b970f9-f898-4be6-819a-dbcdec3ce94f" />
<img width="1669" height="957" alt="image" src="https://github.com/user-attachments/assets/68996fef-d6e9-448c-9b19-d39f4b49d78a" />

---

## 📝 2. Pipeline de Processamento de Linguagem Natural (`pln.py`)

Este algoritmo consiste em um analisador léxico e estatístico interativo que opera em um loop contínuo. Ele transforma blocos de texto bruto em estruturas normalizadas e prontas para alimentação de modelos de Machine Learning ou análise de tópicos.

### 🔹 Técnicas Aplicadas e Justificativas

1. **Tokenização (`word_tokenize`):** Separa o fluxo contínuo de strings em unidades atômicas chamadas tokens (palavras e pontuações). Configurado especificamente para a gramática da língua portuguesa.
    
2. **Normalização Case Insensitive & Limpeza de Pontuação:** Converte todas as palavras para letras minúsculas e remove caracteres especiais contidos em `string.punctuation`. Isso evita que termos idênticos (ex: "Processamento" e "processamento") sejam contados como entidades separadas.
    
3. **Remoção de Stop-Words:** Filtra conectivos estruturais e palavras vazias de significado semântico isolado (como preposições, artigos e pronomes obtidos do `nltk.corpus.stopwords.words('portuguese')`), restando apenas os termos que carregam a real essência da mensagem.
    
4. **Stemming (`SnowballStemmer`):** Reduz cada palavra útil ao seu radical morfológico raiz (ex: "estudantes", "estudar" e "estudo" convergem para o radical comum "estud"). Isso condensa o vocabulário e agrupa palavras da mesma família semântica.
    
5. **Análise de Frequência Contínua (`collections.Counter`):** Realiza uma contagem estatística dos radicais mais abundantes no texto, entregando instantaneamente os top 3 termos mais importantes que definem a temática da mensagem.
    

### 🚀 Como Executar

Execute o arquivo no terminal:
```
python pln.py
```

O programa rodará em um loop interativo no console, permitindo que você digite ou cole múltiplos textos consecutivamente. Para sair, basta pressionar **Enter** deixando o campo de texto vazio.

### Exemplos de textos para teste:
**Texto 1: Tecnologia e Dados**

> "A implementação de algoritmos de Machine Learning em Python exige muita atenção à arquitetura de sistemas. Python é uma linguagem fantástica para trabalhar com dados. Quando a equipe trabalha com dados estruturados, a análise de dados fica muito mais fácil e rápida. Ferramentas visuais como o Power BI ajudam enormemente na análise de dados complexos do dia a dia. O Power BI cria painéis interativos que a equipe de gestão adora. Quando analisamos dados em Python e geramos os relatórios no Power BI, facilitamos a vida de toda a equipe. A equipe de desenvolvimento e a equipe de infraestrutura dependem fortemente dessa análise de dados em Python e da visualização no Power BI para gerenciar os dados da melhor forma."

**Texto 2: Viagem e Pets**

> "Viajar para os Lençóis Maranhenses e explorar a região de Barreirinhas requer um bom planejamento prévio para a viagem. Uma viagem para Barreirinhas é sempre incrivelmente recompensadora. Levar um cachorro junto na viagem, especialmente um cachorro dachshund cheio de energia chamado Bono, torna a viagem muito mais inesquecível e caótica. O cachorro Bono adora correr livremente na areia. Nas dunas de Barreirinhas, Bono correu muito. É divertido levar o cachorro Bono na viagem porque a energia do Bono simplesmente contagia a todos. Uma viagem para Barreirinhas com um cachorro parceiro como o Bono rende fotos lindas do cachorro brincando e ótimas histórias da viagem para contar depois."

**Texto 3: Culinária e Confeitaria**

> "A confeitaria artesanal é uma arte que exige extrema precisão. Na confeitaria, preparar bolos e ovos de Páscoa de chocolate atrai muitos clientes fiéis. Ovos de Páscoa de chocolate com recheios de maracujá e ovos de Páscoa com recheios de coco são, de longe, os favoritos dos clientes. O chocolate utilizado precisa ser de qualidade muito boa. O chocolate bem temperado garante ovos de Páscoa perfeitos, brilhantes e firmes. Nossos clientes sempre pedem ovos de Páscoa com muito chocolate e muitos recheios cremosos. Com um bom chocolate, a confeitaria cresce, os clientes compram mais ovos de Páscoa de chocolate e os clientes elogiam os maravilhosos recheios dos ovos de Páscoa."

**Texto 4: Música e Eventos**

> "A atmosfera de um show de rock ao vivo em um grande estádio é verdadeiramente eletrizante. O show de rock sempre atrai milhares de fãs de rock enlouquecidos. Bandas lendárias de rock como o Guns N' Roses arrastam multidões gigantescas. Um show do Guns N' Roses é sempre um evento histórico e marcante para os fãs da banda. Os fãs do Guns N' Roses cantam cada música a plenos pulmões. O som pesado do rock e a boa música ecoam por todo o show. A música autêntica do Guns N' Roses inspira gerações de fãs. Ir a um show de rock para ouvir a sua música favorita e ver o Guns N' Roses ao vivo é uma experiência inesquecível para os fãs."

**Texto 5: Gestão e Profissional**

> "A gestão da infraestrutura de TI em um setor hospitalar envolve muita responsabilidade. No hospital, a TI precisa estar sempre em estado de alerta. Coordenar uma equipe de TI no help desk do hospital exige que a equipe saiba priorizar cada chamado de suporte recebido. O suporte técnico dedicado aos sistemas do hospital é uma peça fundamental. Se os sistemas do hospital param de funcionar, a equipe de TI e a equipe médica sofrem consequências imediatas. Garantir que o suporte de software e os sistemas funcionem perfeitamente ajuda a manter o fluxo do hospital. A equipe do suporte de TI resolve os problemas críticos dos sistemas para que o hospital não pare, provando diariamente o valor da equipe de TI no hospital."

### 📊 Resultados Esperados

O terminal exibirá um relatório formatado detalhando a redução gradual do volume de dados em cada etapa da esteira de processamento, finalizando com o ranking de palavras-chave.

#### Evidência 1:
<img width="1400" height="698" alt="image" src="https://github.com/user-attachments/assets/498b0b94-2ce7-4b2e-92d3-4fb5f2974d26" />

#### Evidência 2:
<img width="1201" height="643" alt="image" src="https://github.com/user-attachments/assets/33225d5c-c56b-479d-a80d-7b4c3110876c" />


---
