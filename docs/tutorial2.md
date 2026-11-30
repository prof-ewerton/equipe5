Versão revisada, com linguagem genérica, sem divisão por estudantes, sem referências à avaliação ou aos requisitos, e sem as seções solicitadas. Mantive as orientações técnicas e os exemplos parciais.

Escrita

# Tutorial de Desenvolvimento com Python e SQLite

## 1\. Preparação do ambiente

### 1.1. Biblioteca SQLite

O Python possui uma biblioteca nativa chamada `sqlite3`, que permite trabalhar com bancos de dados SQLite sem precisar instalar bibliotecas adicionais.

Para utilizar:

python

```python
import sqlite3
```

### 1.2. Conectando ao banco de dados

A conexão permite executar comandos SQL e acessar os registros armazenados.

Observe a estrutura básica:

python

```python
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
```

- `connect()`: estabelece a conexão com o banco.
- `cursor()`: cria um objeto responsável por executar comandos SQL.
- `commit()`: confirma alterações realizadas no banco.
- `close()`: encerra a conexão.

**Atenção:** operações de inclusão, alteração e exclusão precisam ser confirmadas com `commit()`.

### 1.3. Executando comandos SQL

O método `execute()` permite executar comandos SQL.

Exemplo de consulta:

python

```python
cursor.execute("SELECT * FROM registros")
```

Para recuperar os resultados:

python

```python
registros = cursor.fetchall()
```

Outros métodos importantes:

- `fetchone()`: recupera um único resultado.
- `fetchall()`: recupera todos os resultados.
- `rowcount`: informa a quantidade de linhas afetadas por determinadas operações.

### 1.4. Segurança nas consultas

Evite construir comandos SQL concatenando diretamente valores informados pelo usuário.

Não recomendado:

python

```python
sql = "SELECT * FROM registros WHERE tipo = '" + tipo + "'"
```

Prefira parâmetros:

python

```python
cursor.execute(
    "SELECT * FROM registros WHERE tipo = ?",
    (tipo,)
)
```

Essa prática ajuda a prevenir SQL Injection e problemas com caracteres especiais.

---

## 2\. Conhecendo a estrutura dos dados

Considere uma tabela chamada `registros`, contendo os seguintes atributos:

| Campo | Tipo SQLite | Finalidade |
| --- | --- | --- |
| id | INTEGER | Identificador único |
| string | TEXT | Armazenar texto |
| inteiro | INTEGER | Armazenar números inteiros |
| booleano | INTEGER | Armazenar verdadeiro ou falso |
| tipo | TEXT | Armazenar uma classificação |

No SQLite, os valores booleanos normalmente são representados por:

- `1`: verdadeiro (`True`).
- `0`: falso (`False`).

O identificador deverá ser único para permitir localizar individualmente cada registro.

### 2.1. Identificando registros

Antes de alterar ou excluir um registro, é importante identificar corretamente qual registro será manipulado.

O campo `id` pode ser utilizado como referência.

Estude o funcionamento da cláusula SQL:

sql

```sql
WHERE id = ?
```

Pergunta para reflexão:

Por que utilizar o identificador é mais seguro do que tentar localizar um registro utilizando apenas o conteúdo do campo String?

---

## 3\. Alteração de registros

### 3.1. Localizando o registro

O primeiro passo consiste em recuperar os dados do registro selecionado.

Estude o comando SQL:

sql

```sql
SELECT * FROM registros WHERE id = ?
```

Depois de executar a consulta, utilize `fetchone()` para recuperar os dados.

Verifique o que acontece quando o identificador informado não existe.

A implementação deverá tratar essa situação.

### 3.2. Apresentando os valores atuais

Após localizar o registro, apresente seus atributos para que o usuário possa modificá-los.

Considere a possibilidade de utilizar:

- Campos de texto para String e Tipo;
- Campo numérico para Integer;
- Caixa de seleção ou outra entrada apropriada para Boolean.

O formulário deverá começar preenchido com os valores existentes no banco.

Pesquise como preencher campos de entrada utilizando valores recuperados de uma consulta SQLite.

### 3.3. Atualizando os dados

Para modificar os valores de um registro, utilize o comando SQL `UPDATE`.

Estrutura conceitual:

sql

```sql
UPDATE tabela
SET campo1 = ?, campo2 = ?
WHERE id = ?
```

Observe alguns pontos:

- `UPDATE` identifica a tabela que será modificada.
- `SET` determina os campos que receberão novos valores.
- `WHERE` identifica qual registro será alterado.

**Atenção:** nunca esqueça a cláusula `WHERE` em uma alteração individual. Sem ela, vários registros poderão ser modificados.

### 3.4. Confirmação da alteração

Antes de persistir os dados, solicite a confirmação do usuário.

Após a confirmação:

1. Valide os valores informados.
2. Execute o comando de atualização.
3. Confirme a transação.
4. Apresente uma mensagem de sucesso.

Se o usuário cancelar, os dados originais deverão permanecer inalterados.

### 3.5. Pontos para testar

- Alterar somente o campo String.
- Alterar somente o campo Integer.
- Modificar Boolean de verdadeiro para falso.
- Modificar Boolean de falso para verdadeiro.
- Alterar o campo Tipo.
- Tentar alterar um identificador inexistente.
- Cancelar a operação.
- Informar um valor inválido para Integer.

---

## 4\. Sugestão e reutilização de valores

### 4.1. Recuperando os valores existentes

O SQL possui recursos para recuperar valores sem repetição.

Pesquise a utilização de:

sql

```sql
SELECT DISTINCT tipo FROM registros
```

O comando `DISTINCT` evita que valores repetidos sejam apresentados diversas vezes.

Investigue também como ordenar os resultados utilizando `ORDER BY`.

### 4.2. Apresentando sugestões

A interface deverá permitir que o usuário visualize os valores existentes.

Dependendo da tecnologia utilizada, considere:

- `Combobox` com possibilidade de edição;
- Campo de texto com sugestões;
- Lista de sugestões associada a um campo de entrada.

Se estiver utilizando Tkinter, pesquise o componente `ttk.Combobox` e a configuração de valores editáveis.

### 4.3. Permitindo novos valores

Um ponto importante é não restringir os valores disponíveis.

O usuário deverá conseguir:

- Selecionar um valor já cadastrado.
- Digitar um valor diferente.
- Confirmar a operação utilizando esse novo valor.

Não implemente uma validação que aceite somente os valores recuperados do banco.

### 4.4. Pontos para testar

- Selecionar um valor existente.
- Informar um valor completamente novo.
- Alterar um valor para outro já utilizado.
- Verificar se as sugestões são atualizadas depois de cadastrar novos valores.
- Verificar se valores repetidos aparecem apenas uma vez nas sugestões.

---

## 5\. Exclusão individual de registros

### 5.1. Identificando o registro

Antes de excluir, recupere o registro pelo identificador.

Pesquise o funcionamento da consulta:

sql

```sql
SELECT * FROM registros WHERE id = ?
```

A consulta permite verificar se o registro realmente existe antes de iniciar a exclusão.

A interface deverá apresentar informações suficientes para que o usuário saiba qual registro está prestes a excluir.

### 5.2. Utilizando DELETE

A exclusão de registros no SQLite é realizada utilizando o comando `DELETE`.

Estrutura conceitual:

sql

```sql
DELETE FROM tabela WHERE id = ?
```

Estude a função de cada parte do comando.

**Atenção:** a ausência de `WHERE` pode provocar a exclusão de todos os registros da tabela.

### 5.3. Confirmação da operação

Antes da exclusão definitiva, apresente uma mensagem de confirmação.

A mensagem deverá deixar claro:

- Qual registro será excluído.
- Que a operação é permanente.
- Que o usuário precisa confirmar para continuar.

Se o usuário cancelar, nenhuma alteração deverá ocorrer.

### 5.4. Verificação da exclusão

Depois de confirmar a operação:

1. Execute o comando `DELETE`.
2. Confirme a transação.
3. Atualize a apresentação dos registros.
4. Informe o resultado da operação.

Pesquise a propriedade `rowcount` do cursor para verificar quantas linhas foram afetadas.

### 5.5. Pontos para testar

- Excluir um registro existente.
- Tentar excluir um identificador inexistente.
- Cancelar a exclusão.
- Verificar se o registro desapareceu da consulta.
- Fechar e abrir novamente o sistema para verificar a persistência da exclusão.

---

## 6\. Exclusão em lote por critérios

### 6.1. Funcionamento

É possível excluir vários registros simultaneamente utilizando critérios de pesquisa.

Considere três modalidades:

1. Exclusão por Tipo.
2. Exclusão por Boolean.
3. Exclusão por Integer.

Antes de executar a operação, o sistema deverá informar quantos registros serão excluídos e solicitar confirmação.

### 6.2. Exclusão por Tipo

O usuário deverá informar ou selecionar um valor para o atributo Tipo.

O sistema deverá localizar todos os registros que correspondem ao valor informado.

Estude o comando:

sql

```sql
SELECT COUNT(*) FROM registros WHERE tipo = ?
```

A função `COUNT(*)` permite descobrir a quantidade de registros que atendem a uma condição.

Para efetivar a exclusão, pesquise a combinação de `DELETE` com `WHERE`.

Questão importante:

Como garantir que a quantidade apresentada antes da confirmação corresponda aos registros que serão efetivamente excluídos?

### 6.3. Exclusão por Boolean

O usuário deverá escolher entre:

- Verdadeiro (`True`);
- Falso (`False`).

Lembre-se de que os valores booleanos são normalmente armazenados como números inteiros no SQLite.

Uma consulta poderá utilizar a seguinte condição:

sql

```sql
WHERE booleano = ?
```

A interface deverá converter corretamente a escolha do usuário para o valor armazenado no banco.

Não confunda os valores de texto `"True"` e `"False"` com os valores numéricos `1` e `0`.

### 6.4. Exclusão por Integer

O usuário deverá informar um número inteiro e escolher uma condição:

- Superior ao valor informado.
- Inferior ao valor informado.

Estude os operadores relacionais SQL:

| Operador | Significado |
| --- | --- |
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |
| `=` | Igual |

A operação deverá respeitar a diferença entre valores superiores e inferiores.

### 6.5. Exibindo a quantidade de registros

Antes de excluir, o sistema deverá realizar uma consulta de contagem.

Exemplo de estrutura:

sql

```sql
SELECT COUNT(*) FROM registros WHERE campo = ?
```

A quantidade deverá ser apresentada ao usuário antes da confirmação.

Considere os seguintes cenários:

- Nenhum registro atende ao critério.
- Apenas um registro atende ao critério.
- Muitos registros atendem ao critério.

Se não houver registros correspondentes, não há motivo para solicitar uma confirmação de exclusão.

### 6.6. Organização da operação

Uma boa estratégia é separar a operação em etapas:

1. Receber o critério.
2. Validar os dados informados.
3. Consultar a quantidade de registros.
4. Apresentar a quantidade.
5. Solicitar confirmação.
6. Executar a exclusão.
7. Confirmar a transação.
8. Atualizar a interface.

### 6.7. Cuidados importantes

Evite duplicar toda a lógica de exclusão para cada modalidade.

Estude como utilizar funções para organizar as operações.

Outro cuidado importante envolve a consistência entre a contagem e a exclusão.

Em aplicações que podem receber alterações simultâneas, considere utilizar uma transação para garantir que a verificação e a exclusão ocorram de forma consistente.

### 6.8. Pontos para testar

- Excluir registros de um Tipo existente.
- Informar um Tipo inexistente.
- Excluir registros com Boolean verdadeiro.
- Excluir registros com Boolean falso.
- Excluir registros com Integer superior a determinado valor.
- Excluir registros com Integer inferior a determinado valor.
- Verificar a quantidade antes da exclusão.
- Cancelar a operação.
- Executar uma exclusão quando nenhum registro atende ao critério.

---

## 7\. Pesquisa de registros

### 7.1. Consultas com WHERE

A cláusula `WHERE` é utilizada para estabelecer condições em consultas SQL.

Exemplo:

sql

```sql
SELECT * FROM registros WHERE inteiro > ?
```

A consulta representa uma pesquisa baseada em uma condição numérica.

Estude como adaptar esse conceito para os demais atributos.

### 7.2. Pesquisa por String

Para pesquisar textos, é possível utilizar diferentes operadores.

Pesquise:

- Igualdade (`=`);
- `LIKE`;
- `GLOB`.

O operador `LIKE` permite pesquisar textos utilizando padrões.

Por exemplo, o caractere `%` representa uma sequência de caracteres.

Investigue a diferença entre pesquisar um texto completo e pesquisar apenas parte dele.

### 7.3. Pesquisa por Integer

Para o atributo Integer, considere os operadores relacionais:

- Igual a.
- Maior que.
- Menor que.
- Maior ou igual.
- Menor ou igual.

A interface deverá permitir que o usuário informe o número e a condição desejada.

Valide os valores antes de executar a consulta.

### 7.4. Pesquisa por Boolean

O filtro deverá permitir selecionar:

- Verdadeiro.
- Falso.
- Não aplicar filtro.

Essa terceira possibilidade é importante porque o usuário pode desejar pesquisar somente pelos demais atributos.

Cuidado para não interpretar a ausência de seleção como `False`.

### 7.5. Pesquisa por Tipo

O atributo Tipo deverá aceitar qualquer valor informado pelo usuário.

Não é necessário limitar a pesquisa aos valores anteriormente cadastrados.

A pesquisa deverá permitir que o usuário digite livremente o valor desejado.

Estude como utilizar igualdade ou `LIKE`, conforme o comportamento que sua interface pretende oferecer.

### 7.6. Combinando filtros

O sistema deverá permitir combinar diferentes condições.

Por exemplo:

- String contendo determinada palavra.
- Integer superior a um número.
- Boolean verdadeiro.
- Tipo igual a uma classificação informada.

Para combinar condições simultaneamente, estude o operador SQL:

sql

```sql
AND
```

Pesquise também:

sql

```sql
OR
```

Atenção à diferença entre os dois operadores.

- `AND`: todas as condições precisam ser verdadeiras.
- `OR`: pelo menos uma condição precisa ser verdadeira.

### 7.7. Filtros opcionais

Nem todos os campos precisam ser preenchidos.

O sistema deverá considerar somente os critérios informados pelo usuário.

Uma estratégia possível consiste em construir dinamicamente a consulta SQL.

Pesquise como utilizar:

- Listas para armazenar condições.
- Listas para armazenar parâmetros.
- `append()` para adicionar elementos.
- `join()` para combinar condições.

Exemplo isolado de montagem de condições:

python

```python
condicoes = []
parametros = []

# Adicione condições conforme os filtros preenchidos.
```

Não concatene os valores informados pelo usuário diretamente no SQL.

Os valores devem continuar sendo enviados por parâmetros.

Atenção especial aos operadores: eles não devem ser recebidos livremente como texto SQL do usuário. Utilize opções previamente definidas e validadas pela aplicação.

### 7.8. Tratamento de campos vazios

É necessário definir o comportamento de cada campo.

Exemplos:

- String vazia: não aplicar filtro.
- Integer vazio: não aplicar filtro.
- Boolean não selecionado: não aplicar filtro.
- Tipo vazio: não aplicar filtro.

Considere também se espaços em branco no início ou no final de um texto devem ser removidos antes da pesquisa.

### 7.9. Pontos para testar

- Pesquisar somente por String.
- Pesquisar somente por Integer.
- Pesquisar somente por Boolean.
- Pesquisar somente por Tipo.
- Combinar dois filtros.
- Combinar três filtros.
- Combinar todos os filtros.
- Pesquisar um Tipo que ainda não foi utilizado.
- Executar uma pesquisa sem filtros.
- Executar uma pesquisa sem resultados.

---

## 8\. Paginação dos resultados

### 8.1. Funcionamento

A paginação permite apresentar os resultados de uma pesquisa em páginas.

O usuário deverá conseguir:

- Avançar para a próxima página.
- Voltar para a página anterior.
- Definir quantos registros serão apresentados por página.
- Visualizar a quantidade total de registros encontrados.

### 8.2. LIMIT e OFFSET

O SQLite possui duas cláusulas importantes para implementar paginação:

- `LIMIT`: determina a quantidade máxima de registros retornados.
- `OFFSET`: determina quantos registros devem ser ignorados antes de iniciar os resultados.

Exemplo:

sql

```sql
SELECT * FROM registros LIMIT ? OFFSET ?
```

Pesquise o funcionamento dessas duas cláusulas.

### 8.3. Calculando o deslocamento

Para implementar a paginação, será necessário controlar:

- Página atual.
- Quantidade de registros por página.
- Quantidade total de registros.

Considere a seguinte lógica matemática:

text

```text
deslocamento = (pagina_atual - 1) * registros_por_pagina
```

Reflita sobre o motivo de subtrair 1 da página atual.

### 8.4. Quantidade total de registros

A quantidade total deverá representar todos os registros encontrados pela pesquisa, e não apenas aqueles apresentados na página atual.

Para obter esse valor, utilize:

sql

```sql
SELECT COUNT(*) FROM registros
```

Entretanto, lembre-se de que a contagem deverá respeitar os mesmos filtros utilizados na pesquisa.

Por exemplo, se a pesquisa encontrou 37 registros e a página apresenta apenas 10, a quantidade total deverá continuar sendo 37.

### 8.5. Calculando a quantidade de páginas

Uma vez conhecida a quantidade total de registros e a quantidade exibida por página, é possível calcular o número de páginas.

A lógica matemática é:

text

```text
total_paginas = teto(total_registros / registros_por_pagina)
```

Pesquise a função `math.ceil()` do Python.

Considere também o cenário em que a pesquisa não retorna nenhum resultado.

### 8.6. Navegação entre páginas

A interface deverá controlar a página atual.

Considere as seguintes regras:

- A página inicial é a página 1.
- Não deve ser possível avançar além da última página.
- Não deve ser possível voltar para uma página menor que 1.
- Ao executar uma nova pesquisa, a página atual deverá voltar para a primeira página.

O usuário também deverá conseguir modificar a quantidade de registros exibidos por página.

Quando essa quantidade for alterada, avalie como atualizar a paginação.

### 8.7. Consistência entre pesquisa e paginação

Um cuidado importante é garantir que a paginação utilize exatamente os mesmos filtros da pesquisa original.

Imagine a seguinte situação:

1. O usuário pesquisa registros de determinado Tipo.
2. O sistema encontra 50 registros.
3. O usuário escolhe visualizar 10 registros por página.
4. O sistema apresenta a primeira página.
5. O usuário avança para a segunda página.

A segunda página deverá apresentar os próximos registros que atendem aos mesmos critérios.

Não remova os filtros ao mudar de página.

### 8.8. Ordenação dos resultados

Para que a navegação seja previsível, é importante definir uma ordenação.

Pesquise a utilização de:

sql

```sql
ORDER BY id
```

Sem uma ordenação consistente, os resultados podem não aparecer na sequência esperada entre diferentes consultas.

### 8.9. Pontos para testar

- Pesquisar poucos registros.
- Pesquisar muitos registros.
- Navegar para a próxima página.
- Voltar para a página anterior.
- Tentar avançar além da última página.
- Alterar a quantidade de registros por página.
- Pesquisar novamente estando em outra página.
- Pesquisar sem encontrar resultados.
- Verificar se a quantidade total corresponde a todos os resultados filtrados.

---

## 9\. Boas práticas de implementação

### 9.1. Tratamento de exceções

Operações com banco de dados podem apresentar erros.

Estude a utilização de:

python

```python
try:
    # Operação
    pass
except sqlite3.Error as erro:
    # Tratamento do erro
    pass
```

Não apresente mensagens técnicas complexas diretamente ao usuário.

Procure apresentar mensagens claras e manter informações suficientes para identificar o problema durante o desenvolvimento.

### 9.2. Transações

O SQLite trabalha com transações.

Estude os métodos:

- `commit()`;
- `rollback()`.

O `commit()` confirma as alterações.

O `rollback()` desfaz as alterações ainda não confirmadas.

Utilize transações de maneira adequada para evitar operações parcialmente concluídas.

### 9.3. Validação de dados

Antes de enviar os dados ao banco, verifique:

- Se o Integer realmente contém um número inteiro.
- Se o Boolean está representado corretamente.
- Se os campos obrigatórios foram preenchidos.
- Se o identificador existe.
- Se os critérios de pesquisa são válidos.

### 9.4. Organização das consultas

Evite repetir comandos SQL desnecessariamente.

Procure criar funções específicas para operações semelhantes.

Exemplos de responsabilidades que podem ser separadas:

- Buscar registro por identificador.
- Contar registros.
- Recuperar valores existentes.
- Atualizar registro.
- Excluir registro.
- Pesquisar registros.
- Recuperar uma página de resultados.