Cybersecurity Lab: Ransomware & Keylogger Simulation 🛡️
Este repositório contém o projeto prático desenvolvido para o desafio de Cibersegurança da DIO (Digital Innovation One). O objetivo é demonstrar, em ambiente controlado, o funcionamento técnico de ameaças comuns para fortalecer estratégias de defesa em infraestrutura de TI.

📂 Estrutura do Projeto
O projeto está organizado seguindo as melhores práticas de separação de domínios:

/keylogger: Script de monitoramento de entrada e logs de sistema.

/ransomware: Ferramentas de criptografia (ataque) e descriptografia (recuperação/DRP).

/test_files: Diretório seguro para manipulação de arquivos durante os testes.

☣️ Simulação 1: Ransomware (Criptografia AES-256)
O script rasomware_si.py simula um ataque que sequestra arquivos específicos (.txt, .pdf, .docx), tornando-os inacessíveis.

Funcionamento Técnico:
Geração de Chave: Utiliza a biblioteca cryptography (Fernet) para criar uma chave simétrica.

Criptografia em Massa: Varre o diretório alvo e sobrescreve o conteúdo original.

Persistência de Extensão: Renomeia arquivos para .LOCKED para sinalizar o bloqueio.

Nota de Resgate: Gera automaticamente um arquivo de instruções para a vítima.

Estratégia de Defesa (Visão Infra):
Backups Imutáveis: Manter cópias de segurança em nuvem com versionamento e bloqueio de exclusão.

Princípio do Menor Privilégio: Usuários não devem ter permissão de escrita em pastas críticas do sistema.

EDR/Antivírus: Ferramentas que detectam comportamento anômalo (múltiplas renomeações e escritas rápidas em disco).

⌨️ Simulação 2: Keylogger (Captura de Teclas)
O script keylogger.py demonstra como um malware pode monitorar entradas de teclado em segundo plano.

Funcionamento Técnico:
Intercepção de Eventos: Utiliza a biblioteca pynput para ouvir o hardware de entrada.

Tratamento de Dados: Mapeia teclas especiais (Space, Enter, Backspace) para tornar o log legível para o atacante.

Registro de Log: Salva as capturas de forma incremental no arquivo logs/log_sistema.txt.

Estratégia de Defesa (Visão Suporte):
MFA (Autenticação de Dois Fatores): Mesmo que a senha seja capturada, o acesso é impedido pelo segundo fator.

Monitoramento de Processos: Analistas de suporte devem auditar processos que iniciam com o sistema e não possuem assinatura digital válida.

🛠️ Tecnologias Utilizadas
Linguagem: Python 3.x

Bibliotecas: cryptography (Criptografia), pynput (Monitoramento de Teclado), os (Manipulação de Sistema).

Ambiente: VS Code / Terminal Linux/Windows.

⚠️ Aviso Legal
Este projeto foi desenvolvido estritamente para fins educacionais. O uso destas técnicas em ambientes sem autorização expressa é ilegal e antiético. O foco aqui é a aprendizagem de defesa e resposta a incidentes.
