import nltk
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer
from collections import Counter

# Baixando os pacotes necessários do NLTK (silenciando mensagens longas)
# Mantemos isso FORA do loop para baixar apenas uma vez ao abrir o programa
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)

print("="*50)
print(" INICIANDO ANALISADOR DE TEXTOS ".center(50))
print(" (Pressione Enter com o texto vazio para sair) ".center(50))
print("="*50)

# Criando um loop infinito para continuar pedindo novos textos
while True:
    # Recebendo o texto do utilizador através do terminal
    texto = input("\nIntroduza o texto que deseja analisar (ou deixe em branco para sair) e aperte Enter:\n> ")

    # Verificando se o utilizador digitou efetivamente algo. Se não, o "break" encerra o loop.
    if not texto.strip():
        print("\nNenhum texto introduzido. Encerrando o programa... Até logo!")
        break

    # 1. Tokenização (dividindo o texto em palavras)
    tokens = word_tokenize(texto, language='portuguese')

    # 2. Limpeza: Conversão para minúsculas e remoção de pontuação
    # string.punctuation contém caracteres como !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
    tokens_limpos = [palavra.lower() for palavra in tokens if palavra not in string.punctuation]

    # 3. Remoção de Stop-Words (removendo "de", "para", "o", "a", etc.)
    stop_words = set(stopwords.words('portuguese'))
    tokens_sem_stop = [palavra for palavra in tokens_limpos if palavra not in stop_words]

    # 4. Stemming (Extração do radical das palavras) com SnowballStemmer
    stemmer = SnowballStemmer('portuguese')
    tokens_stemizados = [stemmer.stem(palavra) for palavra in tokens_sem_stop]

    # 5. Análise de Frequência das palavras mais comuns (usando os radicais)
    frequencia = Counter(tokens_stemizados)

    # --- Exibição dos Resultados ---
    print("\n" + "="*50)
    print(" RESULTADO DA ANÁLISE ".center(50))
    print("="*50)

    print(f"\n[ETAPA 1] Total de tokens originais: {len(tokens)}")
    if len(tokens) > 0:
        print(f"Exemplo: {tokens[:8]}...")

    print(f"\n[ETAPA 2] Após remover pontuação e colocar em minúsculas: {len(tokens_limpos)} tokens.")

    print(f"\n[ETAPA 3] Após remover stop-words: {len(tokens_sem_stop)} tokens úteis.")
    if len(tokens_sem_stop) > 0:
        print(f"Exemplo: {tokens_sem_stop[:8]}...")

    print(f"\n[ETAPA 4] A aplicar Stemming (Radicais):")
    if len(tokens_stemizados) > 0:
        print(f"Exemplo: {tokens_stemizados[:8]}...")

    print("\n[ETAPA 5] Top 3 palavras/radicais mais frequentes no texto:")
    if frequencia:
        for palavra, freq in frequencia.most_common(3):
            print(f" -> '{palavra}': apareceu {freq} vez(es)")
    else:
        print("Nenhuma palavra restou para análise após a limpeza (provavelmente só digitou pontuação ou stop-words).")
    
    print("\n" + "-"*50) # Linha divisória para preparar para o próximo texto