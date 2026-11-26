# Spec 002 — Fluxos de portaria

| Fluxo previsto | Aceite | Estado |
|---|---|---|
| Cadastro facial (RF003) | Administrador vincula referência protegida a um aluno por matrícula. Captura inadequada é recusada. | Planejado |
| Tentativa regular (RF003/RF004) | Autorizar somente correspondência única e confiável com presença verificada e aluno ativo. Recusa ou falha resulta em um registro com motivo. | Planejado |
| Controle de passagem (RF004) | Aguardar confirmação de liberação e depois confirmação do sensor no sentido correto. Expirar autorização sem passagem, bloquear novamente e garantir unicidade por tentativa. | Planejado |
| Saída antecipada (RF005/RF004) | Operador seleciona aluno, informa responsável, CPF e motivo. O sistema grava a ocorrência, solicita a liberação no sentido de saída e aguarda o sensor. | Planejado |
| Histórico (RF006) | Exibir resultados persistidos com filtros e ordem mais recente primeiro. | Consulta na fundação, alimentação pelos equipamentos planejada |

A integração deve sinalizar indisponibilidade da câmera ou da catraca e aplicar os parâmetros configurados de confiança, prazo de resposta e janela de passagem. Definir protocolo, configuração e credenciais com o fornecedor dos dispositivos. O histórico registra o resultado sem armazenar a imagem capturada.
