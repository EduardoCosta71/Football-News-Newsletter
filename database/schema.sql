
-- =====================================================
-- DuTech | Football News Newsletter
-- Estrutura do banco de dados
-- =====================================================

IF DB_ID('FootBallNewsDB') IS NULL
BEGIN
    CREATE DATABASE FootBallNewsDB;
END;
GO

USE FootBallNewsDB;
GO

-- =====================================================
-- TABELA: Inscritos
-- =====================================================

IF OBJECT_ID('dbo.Inscritos', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Inscritos (
        Id INT IDENTITY(1,1) PRIMARY KEY,
        Nome NVARCHAR(100) NOT NULL,
        Email NVARCHAR(255) NOT NULL UNIQUE,
        Ativo BIT NOT NULL DEFAULT 1,
        DataCadastro DATETIME2(7) NOT NULL DEFAULT SYSDATETIME(),
        TokenCancelamento NVARCHAR(100) NULL
    );
END;
GO

-- =====================================================
-- TABELA: Noticias
-- =====================================================

IF OBJECT_ID('dbo.Noticias', 'U') IS NULL
BEGIN
    CREATE TABLE dbo.Noticias (
        Id INT IDENTITY(1,1) PRIMARY KEY,
        Titulo NVARCHAR(500) NOT NULL,
        Descricao NVARCHAR(MAX) NULL,
        Link NVARCHAR(1000) NOT NULL,
        ResumoIA NVARCHAR(MAX) NULL,
        DataPublicacao DATETIME2(7) NULL,
        DataCadastro DATETIME2(7) NULL DEFAULT SYSDATETIME()
    );
END;
GO
