CREATE DATABASE IF NOT EXISTS `App_Cobro`;

USE `App_Cobro`;


CREATE TABLE IF NOT EXISTS `User` (
  `dni` int PRIMARY KEY,
  `name` varchar(25),
  `last_name` varchar(25),
  `birth_day` date,
  `credit_card` int(16),
  `expiring_date` date,
  `CVV` int(3)
);

CREATE TABLE IF NOT EXISTS `Product` (
  `id` int PRIMARY KEY,
  `name` varchar(50)
);

CREATE TABLE IF NOT EXISTS `Venta` (
  `id` int PRIMARY KEY,
  `id_product` int,
  `dni_customer` int
);

ALTER TABLE `Venta` ADD FOREIGN KEY (`dni_customer`) REFERENCES `User` (`dni`);

ALTER TABLE `Venta` ADD FOREIGN KEY (`id_product`) REFERENCES `Product` (`id`);
