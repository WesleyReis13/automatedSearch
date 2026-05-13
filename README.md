# Edge Rewards Automation

Projeto pessoal com o objetivo de automatizar buscas no navegador Edge para ganhar pontos no Microsoft Rewards.

---

# Instalação

## 1. Clone o repositório

```bash
git clone https://github.com/WesleyReis13/automatedSearch
```

---

## 2. Acesse a pasta do projeto

```bash
cd automatedSearch
```

---

## 3. Instale o Docker

Baixe e instale o Docker Desktop:

* Windows / macOS:
  https://www.docker.com/products/docker-desktop/

Após a instalação, verifique se o Docker está funcionando:

```bash
docker --version
```

---

## 4. Crie a imagem Docker

Execute o comando abaixo na raiz do projeto:

```bash
docker build -t edge-bot .
```

---

## 5. Execute o container

```bash
docker run edge-bot
```

---

# Tecnologias utilizadas

* Python
* Selenium
* Docker
* Schedule

---

# Observações

* O projeto utiliza automação com Selenium para realizar pesquisas automaticamente no Bing.
* O navegador é executado em modo headless dentro do container Docker.
* É necessário ter o Docker Desktop em execução antes de iniciar o projeto.
