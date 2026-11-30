# SEGUNDO DIA AVALIAÇÃO

CARLOS: RF01 e RF02
MATEUS AGUIAR: RF03 e RF04

## RF01 — Alterar registro

Disponibilizar a edição dos dados de um registro previamente cadastrado, possibilitando a modificação dos atributos String, Integer, Boolean e Tipo. Os valores atuais deverão ser apresentados para edição e as alterações persistidas no banco de dados SQLite após a confirmação do usuário.

## RF02 — Sugestão e reutilização de tipos na alteração

Disponibilizar sugestões dos valores de Tipo já utilizados em registros anteriormente cadastrados, possibilitando ao usuário selecionar um tipo existente ou informar livremente um novo valor. A utilização de novos valores não deverá ser restringida.

## RF03 — Excluir registro

Disponibilizar a exclusão individual de registros previamente cadastrados, mediante identificação e confirmação da operação. Após a confirmação, o registro deverá ser removido permanentemente do banco de dados SQLite.

## RF04 — Exclusão em lote por critérios

Disponibilizar a exclusão simultânea de múltiplos registros com base nos seguintes critérios:

- Por Tipo: excluir todos os registros associados a um determinado valor do atributo Tipo, informado ou selecionado pelo usuário.
- Por Boolean: excluir todos os registros cujo atributo Boolean possua o valor `true` ou `false`, conforme seleção do usuário.
- Por Integer: excluir todos os registros cujo atributo Integer possua valor superior ou inferior a um número informado pelo usuário.

Antes de efetivar a operação, deverá ser apresentada a quantidade de registros que serão excluídos, seguida de uma solicitação de confirmação. A exclusão deverá ser realizada no banco de dados SQLite.