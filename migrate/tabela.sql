CREATE DATABASE IF NOT EXISTS chicofinancias;
USE chicofinancias;

CREATE TABLE IF NOT EXISTS tb_usuarios(
 id_usuario INT(10)PRIMARY KEY auto_increment,
 login VARCHAR(50),
 senha VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS tb_categorias(
 id_categoria INT(10)PRIMARY KEY auto_increment,
 id_usuario INT(10)PRIMARY KEY auto_increment,
 nome VARCHAR(100),
 login VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS tb_despesas(
 id_despesas INT(10) PRIMARY KEY auto_increment,
 id_usuario INT(10)PRIMARY KEY auto_increment,
 id_categoria_0 NUMERIC(10) NOT NULL,
 dt_despesa DATE,
 hora TIME ,
 valor DECIMAL(30,2),
 descricao VARCHAR(200),
 id_categoria NUMERIC(10)
);

ALTER TABLE tb_despesas ADD CONSTRAINT FK_tb_despesas_0 FOREIGN KEY (id_usuario) REFERENCES tb_usuarios (id_usuario);
ALTER TABLE tb_despesas ADD CONSTRAINT FK_tb_despesas_1 FOREIGN KEY (id_categoria_0,id_usuario) REFERENCES tb_categorias (id_categoria,id_usuario);

