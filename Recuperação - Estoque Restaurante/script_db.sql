CREATE TABLE produtos(
ID SERIAL PRIMARY KEY,
nome VARCHAR(20) NOT NULL,
descricao VARCHAR(100),
quantidade INTEGER NOT NULL,
unidade_medida VARCHAR(20) NOT NULL,
fornecedor VARCHAR(20),
lote VARCHAR(10),
tipo_corte VARCHAR(20),
cond_armazenamento VARCHAR(20),
validade DATE
);

CREATE TABLE usuarios(
ID SERIAL PRIMARY KEY,
nome VARCHAR(40) NOT NULL,
senha VARCHAR(10)NOT NULL,
email VARCHAR(20)
);


CREATE TABLE estoque(
ID SERIAL PRIMARY KEY,
id_produto VARCHAR(10),
id_usuario VARCHAR(10),
quantidade INTEGER,
unidade_medida VARCHAR(20),
lote VARCHAR(10),
validade DATE,
tipo_movimentação VARCHAR (10),
data_movimentacao TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE estoque ADD COLUMN nome VARCHAR(20);

SELECT * FROM produtos
SELECT * FROM usuarios
SELECT * FROM estoque