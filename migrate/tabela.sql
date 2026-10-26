CREATE DATABASE IF NOT EXISTS chicofinancias;
USE chicofinancias;

CREATE TABLE IF NOT EXISTS tb_usuarios(
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    login VARCHAR(50),
    senha VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS tb_categorias(
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    nome VARCHAR(100),
    login VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS tb_despesas(
    id_despesas INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_categoria NUMERIC(10) NOT NULL,
    dt_despesa DATE,
    hora TIME,
    valor DECIMAL(30,2),
    descricao VARCHAR(200)
);


ALTER TABLE tb_categorias 
ADD CONSTRAINT FK_tb_categorias_usuario 
FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario);


ALTER TABLE tb_despesas 
ADD CONSTRAINT FK_tb_despesas_usuario 
FOREIGN KEY (id_usuario) REFERENCES tb_usuarios(id_usuario);