create table Livros(
ISBN SERIAL PRIMARY KEY,
Titulo VARCHAR (40),
AnoPublicacao INT,
Edicao INT,
EditoraID INT
)
create table Autores(
AutorID SERIAL PRIMARY KEY,
Nome VARCHAR(20),
Sobrenome VARCHAR(20),
DataNascimento DATE
)
create table Editoras (
EditoraID SERIAL PRIMARY KEY,
Nome VARCHAR(40),
Endereco VARCHAR (50)
)
create table Usuarios(
UsuarioID SERIAL PRIMARY KEY,
Nome VARCHAR(50),
Endereco VARCHAR(50),
Telefone VARCHAR (11)
)
create table Emprestimos(
EmprestimoID SERIAL PRIMARY KEY,
UsuarioID INT,
ISBN VARCHAR (13),
DataEmprestimo DATE,
DataDevolucao DATE
)
create table Reservas(
ReservaID SERIAL PRIMARY KEY,
UsuarioID INT,
ISBN VARCHAR (13),
DataReserva DATE
)
create table LivroAutor (
ISBN SERIAL PRIMARY KEY,
AutorID INT
)