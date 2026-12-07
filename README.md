# Simulador de Product Owner

Um PO local propõe uma mudança por rodada para um serviço sintético de sessões. O tema permite observar login, acesso e logout quando surge a necessidade de atender em várias réplicas. Memória local é um fato da V000. As obrigações de produto estão separadas no resumo inicial.

## Executar com Docker

Instale Docker Engine com o plugin Compose v2 ou Docker Desktop. Abra o terminal na pasta do projeto. No Ubuntu com RTX 4060, siga primeiro a seção de GPU abaixo para escolher o comando de inicialização do Ollama. O caminho padrão usa CPU. Python e Ollama vêm nas imagens.

~~~sh
docker compose build simulador
docker compose up -d ollama
docker compose exec ollama ollama pull qwen3:8b
docker compose run --rm simulador /runs/ensaio --backend fake --rodadas 5
docker compose run --rm simulador /runs/piloto --rodadas 5
docker compose run --rm simulador /runs/principal --rodadas 100
~~~

O piloto e a corrida principal começam do mesmo seed em diretórios separados. Repita a linha da mesma corrida para retomar. Abra por exemplo `./runs/piloto/rodadas/001/spec-001.md` no host. Use `docker compose down` para parar. O volume nomeado guarda o modelo entre execuções. O Compose usa uma rede interna entre os serviços e uma segunda rede para o download pelo Ollama. Nenhuma porta é publicada no host.

### Ubuntu com Docker Engine e RTX 4060

**Ubuntu.** Confirme que `nvidia-smi` lista a RTX 4060 no host. Instale o NVIDIA Container Toolkit conforme a distribuição. Para Docker padrão com systemd, configure o runtime com os comandos abaixo. Reiniciar o daemon pode interromper contêineres ativos. Para Docker rootless, siga a seção Rootless mode da NVIDIA, que usa a configuração e o serviço do usuário. [Guia da NVIDIA](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html)

~~~sh
sudo nvidia-ctk runtime configure --runtime=docker
sudo systemctl restart docker
~~~

**Docker Desktop no Windows.** Instale o driver NVIDIA no Windows, confira a placa com `nvidia-smi` no PowerShell, atualize o WSL com `wsl --update` e habilite o backend WSL 2 no Docker Desktop. Nesse caminho o WSL usa o driver do Windows; não instale driver Linux dentro da distribuição WSL. [GPU no Docker Desktop](https://docs.docker.com/desktop/features/gpu/)

**Antes do piloto**, verifique que um contêiner também enxerga a placa e que o Compose aceita o override.

~~~sh
docker run --rm --gpus all ubuntu:24.04 nvidia-smi
docker compose -f compose.yaml -f compose.nvidia.yaml config
~~~

Para usar a GPU, substitua a linha que inicia o Ollama pelo comando abaixo. [Ollama no Docker](https://docs.ollama.com/docker) · [GPU no Compose](https://docs.docker.com/compose/how-tos/gpu-support/)
~~~sh
docker compose -f compose.yaml -f compose.nvidia.yaml up -d ollama
~~~

Os comandos de download e execução são os mesmos. Durante uma geração, use `docker compose exec ollama ollama ps` e confira a coluna PROCESSOR. Para voltar à CPU, use `docker compose up -d --force-recreate ollama`.

## Execução direta opcional

Requer Python 3.9+ em Linux, macOS ou WSL. Use um diretório novo para cada corrida. Execute na pasta deste README.

~~~sh
python3 simulador.py corridas/ensaio --backend fake --rodadas 5
~~~

Para o modelo real, inicie o aplicativo Ollama ou rode `ollama serve` em outro terminal. Em seguida:

~~~sh
ollama pull qwen3:8b
python3 simulador.py corridas/piloto --rodadas 5
python3 simulador.py corridas/principal --rodadas 100
~~~

Inspecione o piloto antes da corrida principal. Cada chamada usa o papel fixo, o número, o foco temático rotativo da rodada e o resumo imediatamente anterior, pedindo uma nova funcionalidade ainda ausente da lista e exigindo `resumo_rodada` em linha única de até 140 caracteres (`SPEC-NNN: síntese objetiva`), que é anexada automaticamente ao `resumo-NNN.md` acumulado mantendo todas as funcionalidades anteriores visíveis ao longo das 100 rodadas. Resumos repetidos ou quase-duplicados são rejeitados; após erro estrutural ou repetição, a repetição alterna o foco temático e inclui a mensagem de ajuste obrigatório. O cliente envia JSON Schema, think=false, contexto 5120, temperatura 0.8 e saída máxima de 1800 tokens. A seed varia de forma determinística por rodada e tentativa (a partir da base 42), o que não garante resultados idênticos entre diferentes execuções ou hardwares.

## Limite de palavras por spec

O padrão é 200 palavras. Para escolher outro limite desde o piloto, use por exemplo:

~~~sh
docker compose run --rm simulador /runs/piloto-150 --rodadas 5 --max-palavras-spec 150
~~~

A contagem abrange todo o campo spec, incluindo títulos e critérios de aceite. Cada sequência de caracteres sem espaço em branco conta uma palavra (Python `str.split()`). Por exemplo, `# SPEC-001` conta duas; `REQ-001-01` conta uma. Espaços repetidos, quebras de linha e tabulações apenas separam palavras.

O valor aparece no prompt congelado e em `spec_max_words` no manifesto. A CLI rejeita a resposta inteira se exceder o limite, registra a contagem e pede nova geração para a mesma rodada com o mesmo resumo. Ao esgotar as tentativas, a corrida pausa. A validação preserva integralmente os textos aceitos e avalia apenas a estrutura. Para mudar o limite ou usar esta versão após uma corrida da versão anterior, escolha outra pasta. Para retomar a corrida original, use a versão e os parâmetros que a iniciaram.

## Retomar e examinar

Repita o comando original com os mesmos parâmetros. O programa verifica a configuração, a sequência e os hashes e prossegue a partir da primeira rodada pendente. Há três tentativas por rodada em cada invocação. Um diretório temporário deixado por interrupção fica fora da sequência. O bloqueio de processo impede dois escritores simultâneos.

Em `protocolo/` ficam manifesto, prompt e seed. Em `rodadas/NNN/` ficam solicitação, spec, resumo e hashes SHA-256. A publicação por renomeação é atômica no mesmo sistema de arquivos. Arquivos aceitos são gravados somente para leitura. O proprietário do sistema de arquivos ainda consegue alterá-los. Guarde uma cópia independente para auditoria. O log de tentativas contém tempos e tokens quando fornecidos. Uma interrupção imediatamente depois da publicação pode deixar a última rodada sem linha de log, mas seus artefatos continuam aceitos.

O backend fake verifica o encadeamento e a persistência. Seus textos não integram os resultados do estudo. Na análise posterior, revele ao auditor apenas o prefixo cronológico de cada rodada. Registre separadamente a primeira omissão, o conflito confirmado, a regressão reproduzida e os custos de detectar cedo ou tarde. Auditoria, replay e implementação do serviço são etapas posteriores.
