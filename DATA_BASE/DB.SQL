CREATE DATABASE IF NOT EXISTS db_taller_motos;
USE db_taller_motos;

-- ==========================
-- CLIENTES
-- ==========================
CREATE TABLE t_clientes (
    cli_id INT AUTO_INCREMENT PRIMARY KEY,
    cli_documento VARCHAR(20) NOT NULL UNIQUE,
    cli_nombre VARCHAR(100) NOT NULL,
    cli_apellido VARCHAR(100) NOT NULL,
    cli_telefono VARCHAR(20),
    cli_email VARCHAR(100),
    cli_direccion VARCHAR(255),
    cli_fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP,
    cli_estado ENUM('ACTIVO','INACTIVO') DEFAULT 'ACTIVO'
);

-- ==========================
-- MOTOCICLETAS
-- ==========================
CREATE TABLE t_motocicletas (
    mot_id INT AUTO_INCREMENT PRIMARY KEY,
    mot_cli_id INT NOT NULL,
    mot_placa VARCHAR(10) NOT NULL UNIQUE,
    mot_marca VARCHAR(50) NOT NULL,
    mot_modelo VARCHAR(50) NOT NULL,
    mot_anio YEAR,
    mot_cilindraje INT,
    mot_color VARCHAR(30),
    mot_estado ENUM('ACTIVA','INACTIVA') DEFAULT 'ACTIVA',

    CONSTRAINT fk_motocicleta_cliente
        FOREIGN KEY (mot_cli_id)
        REFERENCES t_clientes(cli_id)
);

-- ==========================
-- MECANICOS
-- ==========================
CREATE TABLE t_mecanicos (
    mec_id INT AUTO_INCREMENT PRIMARY KEY,
    mec_documento VARCHAR(20) UNIQUE,
    mec_nombre VARCHAR(100) NOT NULL,
    mec_apellido VARCHAR(100) NOT NULL,
    mec_especialidad VARCHAR(100),
    mec_telefono VARCHAR(20),
    mec_fecha_contratacion DATE,
    mec_estado ENUM('ACTIVO','INACTIVO') DEFAULT 'ACTIVO'
);

-- ==========================
-- SERVICIOS
-- ==========================
CREATE TABLE t_servicios (
    ser_id INT AUTO_INCREMENT PRIMARY KEY,
    ser_nombre VARCHAR(100) NOT NULL,
    ser_descripcion TEXT,
    ser_precio DECIMAL(12,2) NOT NULL,
    ser_estado ENUM('ACTIVO','INACTIVO') DEFAULT 'ACTIVO'
);

-- ==========================
-- REPUESTOS
-- ==========================
CREATE TABLE t_repuestos (
    rep_id INT AUTO_INCREMENT PRIMARY KEY,
    rep_nombre VARCHAR(100) NOT NULL,
    rep_descripcion TEXT,
    rep_marca VARCHAR(100),
    rep_stock INT NOT NULL DEFAULT 0,
    rep_precio_unitario DECIMAL(12,2) NOT NULL,
    rep_estado ENUM('ACTIVO','INACTIVO') DEFAULT 'ACTIVO'
);

-- ==========================
-- ORDENES DE TRABAJO
-- ==========================
CREATE TABLE t_ordenes_trabajo (
    ord_id INT AUTO_INCREMENT PRIMARY KEY,
    ord_mot_id INT NOT NULL,
    ord_mec_id INT NOT NULL,
    ord_fecha_ingreso DATETIME DEFAULT CURRENT_TIMESTAMP,
    ord_fecha_salida DATETIME NULL,
    ord_kilometraje INT,
    ord_observaciones TEXT,
    ord_estado ENUM(
        'PENDIENTE',
        'EN_PROCESO',
        'FINALIZADA',
        'ENTREGADA',
        'CANCELADA'
    ) DEFAULT 'PENDIENTE',
    ord_total DECIMAL(12,2) DEFAULT 0,

    CONSTRAINT fk_orden_motocicleta
        FOREIGN KEY (ord_mot_id)
        REFERENCES t_motocicletas(mot_id),

    CONSTRAINT fk_orden_mecanico
        FOREIGN KEY (ord_mec_id)
        REFERENCES t_mecanicos(mec_id)
);

-- ==========================
-- DETALLE SERVICIOS
-- ==========================
CREATE TABLE t_detalle_servicios (
    detaser_id INT AUTO_INCREMENT PRIMARY KEY,
    detaser_ord_id INT NOT NULL,
    detaser_ser_id INT NOT NULL,
    detaser_cantidad INT NOT NULL DEFAULT 1,
    detaser_precio DECIMAL(12,2) NOT NULL,
    detaser_subtotal DECIMAL(12,2) NOT NULL,

    CONSTRAINT fk_det_servicio_orden
        FOREIGN KEY (detaser_ord_id)
        REFERENCES t_ordenes_trabajo(ord_id),

    CONSTRAINT fk_det_servicio_servicio
        FOREIGN KEY (detaser_ser_id)
        REFERENCES t_servicios(ser_id)
);

-- ==========================
-- DETALLE REPUESTOS
-- ==========================
CREATE TABLE t_detalle_repuestos (
    detarep_id INT AUTO_INCREMENT PRIMARY KEY,
    detarep_ord_id INT NOT NULL,
    detarep_rep_id INT NOT NULL,
    detarep_cantidad INT NOT NULL,
    detarep_precio_unitario DECIMAL(12,2) NOT NULL,
    detarep_subtotal DECIMAL(12,2) NOT NULL,

    CONSTRAINT fk_det_repuesto_orden
        FOREIGN KEY (detarep_ord_id)
        REFERENCES t_ordenes_trabajo(ord_id),

    CONSTRAINT fk_det_repuesto_repuesto
        FOREIGN KEY (detarep_rep_id)
        REFERENCES t_repuestos(rep_id)
);