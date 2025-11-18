-- create database AulaPython;

Use AulaPython;

create table estudantes(
	ID INT PRIMARY KEY,
	Nome NVARCHAR(50),
	Idade INT,
	Nota FLOAT
);

INSERT INTO estudantes(ID, Nome, Idade, Nota) VALUES
(1,'Gabriella', 19, 8.5),
(2,'Pedro', 20, 7.8),
(3,'Pedro Duarte', 21, 9.8),
(4,'Caroll', 24, 6.9);