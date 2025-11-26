create table produtos(
id serial primary key,
nome VARCHAR(10),
descricao VARCHAR,
malha VARCHAR,
tamanho VARCHAR(5)
);
select * from produtos
create table estoque(
id serial primary key,
quantidade INTEGER,
categoria VARCHAR(10),
cor VARCHAR,
entrada VARCHAR(10),
saida VARCHAR(10)
);
select * from estoque
