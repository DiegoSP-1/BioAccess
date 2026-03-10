create database if not exists Bioaccess;
use Bioaccess;

create table if not exists Usuario(
id_usuario int(11) not null primary key,
otp varchar(10),
nom_usuario varchar(30),
apell_usuario varchar(30),
carrera varchar(60),
cuatrimestre varchar (50),
estatus varchar (50))
engine = InnoDB;

create table if not exists Biometria(
id_bio int(11) not null primary key,
id_usuario1 int(11),
foreign key (id_usuario1) references Usuario (id_usuario) 
on delete cascade on update cascade)
engine = InnoDB;

create table if not exists Acceso(
id_access int(11) not null primary key,
fecha date,
hora int(11),
tipo varchar(15))
engine = InnoDB;

create table if not exists Administracion(
id_admin int(11) not null primary key,
mantenimiento varchar(90),
id_usuario2 int(11),
id_access1 int(11),
foreign key (id_usuario2) references Usuario (id_usuario)
on update cascade on delete cascade,
foreign key (id_access1) references Acceso (id_access)
on update cascade on delete cascade)
engine = InnoDB;

