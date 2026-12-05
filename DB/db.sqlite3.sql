BEGIN TRANSACTION;
CREATE TABLE "Categories" (
	"CategoryID"	INTEGER NOT NULL UNIQUE,
	"Category"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("CategoryID" AUTOINCREMENT)
);
INSERT INTO "Categories" VALUES(1,'Рюкзаки');
INSERT INTO "Categories" VALUES(2,'Спальное снаряжение');
INSERT INTO "Categories" VALUES(3,'Укрытия');
CREATE TABLE "Manufacturers" (
	"ManufacturerID"	INTEGER NOT NULL UNIQUE,
	"Manufacturer"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("ManufacturerID" AUTOINCREMENT)
);
INSERT INTO "Manufacturers" VALUES(1,'Белый склон');
INSERT INTO "Manufacturers" VALUES(2,'Вольный ветер');
INSERT INTO "Manufacturers" VALUES(3,'Земляника');
INSERT INTO "Manufacturers" VALUES(4,'Лесная артель');
INSERT INTO "Manufacturers" VALUES(5,'Речной берег');
INSERT INTO "Manufacturers" VALUES(6,'Северная нить');
INSERT INTO "Manufacturers" VALUES(7,'Скальный двор');
INSERT INTO "Manufacturers" VALUES(8,'Тихий лагерь');
CREATE TABLE "OrderItems" (
	"OrderItemID"	INTEGER NOT NULL UNIQUE,
	"OrdersID"	INTEGER NOT NULL,
	"ProductVariantID"	INTEGER NOT NULL,
	"Quantity"	INTEGER NOT NULL CHECK("Quantity" > 0),
	"UnitPrice"	REAL NOT NULL CHECK("UnitPrice" >= 0),
	PRIMARY KEY("OrderItemID" AUTOINCREMENT),
	UNIQUE("OrdersID","ProductVariantID"),
	FOREIGN KEY("OrdersID") REFERENCES "Orders"("OrdersID") ON UPDATE CASCADE ON DELETE CASCADE,
	FOREIGN KEY("ProductVariantID") REFERENCES "Product_Variants"("ProductVariantID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "OrderItems" VALUES(1,1,1,1,3490.0);
INSERT INTO "OrderItems" VALUES(2,1,32,2,11200.0);
INSERT INTO "OrderItems" VALUES(3,1,81,1,1890.0);
INSERT INTO "OrderItems" VALUES(4,2,8,2,3860.0);
INSERT INTO "OrderItems" VALUES(5,2,54,1,5680.0);
INSERT INTO "OrderItems" VALUES(6,2,70,1,5930.0);
INSERT INTO "OrderItems" VALUES(7,3,6,1,4280.0);
INSERT INTO "OrderItems" VALUES(8,3,16,1,8880.0);
INSERT INTO "OrderItems" VALUES(9,3,38,2,22490.0);
INSERT INTO "OrderItems" VALUES(10,4,10,1,5120.0);
INSERT INTO "OrderItems" VALUES(11,4,29,2,14850.0);
INSERT INTO "OrderItems" VALUES(12,4,69,1,8950.0);
INSERT INTO "OrderItems" VALUES(13,5,32,2,11200.0);
INSERT INTO "OrderItems" VALUES(14,5,42,1,13560.0);
INSERT INTO "OrderItems" VALUES(15,5,49,1,4200.0);
INSERT INTO "OrderItems" VALUES(16,6,21,1,12490.0);
INSERT INTO "OrderItems" VALUES(17,6,43,1,26900.0);
INSERT INTO "OrderItems" VALUES(18,6,65,2,7680.0);
INSERT INTO "OrderItems" VALUES(19,7,25,1,13760.0);
INSERT INTO "OrderItems" VALUES(20,7,56,2,6480.0);
INSERT INTO "OrderItems" VALUES(21,7,84,1,4970.0);
INSERT INTO "OrderItems" VALUES(22,8,17,2,8880.0);
INSERT INTO "OrderItems" VALUES(23,8,61,1,9820.0);
INSERT INTO "OrderItems" VALUES(24,8,73,1,9280.0);
INSERT INTO "OrderItems" VALUES(25,9,15,1,3562.5);
INSERT INTO "OrderItems" VALUES(26,9,34,1,11880.0);
INSERT INTO "OrderItems" VALUES(27,9,89,2,990.0);
INSERT INTO "OrderItems" VALUES(28,10,22,1,8235.0);
INSERT INTO "OrderItems" VALUES(29,10,59,2,3877.5);
INSERT INTO "OrderItems" VALUES(30,10,78,1,4680.0);
CREATE TABLE "Orders" (
	"OrdersID"	INTEGER NOT NULL UNIQUE,
	"Number"	INTEGER NOT NULL UNIQUE,
	"OrderDate"	TEXT NOT NULL CHECK("OrderDate" GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
	"UserID"	INTEGER NOT NULL,
	PRIMARY KEY("OrdersID" AUTOINCREMENT),
	FOREIGN KEY("UserID") REFERENCES "Users"("UserID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "Orders" VALUES(1,7001,'2027-04-12',12);
INSERT INTO "Orders" VALUES(2,7002,'2027-04-30',13);
INSERT INTO "Orders" VALUES(3,7003,'2027-05-01',14);
INSERT INTO "Orders" VALUES(4,7004,'2027-05-04',15);
INSERT INTO "Orders" VALUES(5,7005,'2027-05-10',16);
INSERT INTO "Orders" VALUES(6,7006,'2027-05-16',17);
INSERT INTO "Orders" VALUES(7,7007,'2027-05-24',18);
INSERT INTO "Orders" VALUES(8,7008,'2027-05-31',19);
INSERT INTO "Orders" VALUES(9,7009,'2027-06-01',20);
INSERT INTO "Orders" VALUES(10,7010,'2027-06-01',12);
CREATE TABLE "Product_Variants" (
	"ProductVariantID"	INTEGER NOT NULL UNIQUE,
	"ProductID"	TEXT NOT NULL,
	"VariantID"	INTEGER NOT NULL,
	PRIMARY KEY("ProductVariantID" AUTOINCREMENT),
	UNIQUE("ProductID","VariantID"),
	FOREIGN KEY("ProductID") REFERENCES "Products"("ProductID") ON UPDATE CASCADE ON DELETE RESTRICT,
	FOREIGN KEY("VariantID") REFERENCES "Variants"("VariantID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "Product_Variants" VALUES(1,'TR-001',3);
INSERT INTO "Product_Variants" VALUES(2,'TR-001',4);
INSERT INTO "Product_Variants" VALUES(3,'TR-001',16);
INSERT INTO "Product_Variants" VALUES(4,'TR-002',4);
INSERT INTO "Product_Variants" VALUES(5,'TR-002',16);
INSERT INTO "Product_Variants" VALUES(6,'TR-002',20);
INSERT INTO "Product_Variants" VALUES(7,'TR-003',10);
INSERT INTO "Product_Variants" VALUES(8,'TR-003',19);
INSERT INTO "Product_Variants" VALUES(9,'TR-003',21);
INSERT INTO "Product_Variants" VALUES(10,'TR-004',16);
INSERT INTO "Product_Variants" VALUES(11,'TR-004',20);
INSERT INTO "Product_Variants" VALUES(12,'TR-004',23);
INSERT INTO "Product_Variants" VALUES(13,'TR-005',19);
INSERT INTO "Product_Variants" VALUES(14,'TR-005',21);
INSERT INTO "Product_Variants" VALUES(15,'TR-005',23);
INSERT INTO "Product_Variants" VALUES(16,'TR-006',24);
INSERT INTO "Product_Variants" VALUES(17,'TR-006',26);
INSERT INTO "Product_Variants" VALUES(18,'TR-006',27);
INSERT INTO "Product_Variants" VALUES(19,'TR-007',29);
INSERT INTO "Product_Variants" VALUES(20,'TR-007',31);
INSERT INTO "Product_Variants" VALUES(21,'TR-007',32);
INSERT INTO "Product_Variants" VALUES(22,'TR-008',26);
INSERT INTO "Product_Variants" VALUES(23,'TR-008',29);
INSERT INTO "Product_Variants" VALUES(24,'TR-008',31);
INSERT INTO "Product_Variants" VALUES(25,'TR-009',31);
INSERT INTO "Product_Variants" VALUES(26,'TR-009',32);
INSERT INTO "Product_Variants" VALUES(27,'TR-009',34);
INSERT INTO "Product_Variants" VALUES(28,'TR-010',32);
INSERT INTO "Product_Variants" VALUES(29,'TR-010',34);
INSERT INTO "Product_Variants" VALUES(30,'TR-010',35);
INSERT INTO "Product_Variants" VALUES(31,'TR-011',1);
INSERT INTO "Product_Variants" VALUES(32,'TR-011',15);
INSERT INTO "Product_Variants" VALUES(33,'TR-011',22);
INSERT INTO "Product_Variants" VALUES(34,'TR-012',15);
INSERT INTO "Product_Variants" VALUES(35,'TR-012',22);
INSERT INTO "Product_Variants" VALUES(36,'TR-012',25);
INSERT INTO "Product_Variants" VALUES(37,'TR-013',1);
INSERT INTO "Product_Variants" VALUES(38,'TR-013',15);
INSERT INTO "Product_Variants" VALUES(39,'TR-013',22);
INSERT INTO "Product_Variants" VALUES(40,'TR-014',15);
INSERT INTO "Product_Variants" VALUES(41,'TR-014',22);
INSERT INTO "Product_Variants" VALUES(42,'TR-014',25);
INSERT INTO "Product_Variants" VALUES(43,'TR-015',25);
INSERT INTO "Product_Variants" VALUES(44,'TR-015',28);
INSERT INTO "Product_Variants" VALUES(45,'TR-015',30);
INSERT INTO "Product_Variants" VALUES(46,'TR-016',15);
INSERT INTO "Product_Variants" VALUES(47,'TR-016',22);
INSERT INTO "Product_Variants" VALUES(48,'TR-016',25);
INSERT INTO "Product_Variants" VALUES(49,'TR-017',15);
INSERT INTO "Product_Variants" VALUES(50,'TR-017',25);
INSERT INTO "Product_Variants" VALUES(51,'TR-017',30);
INSERT INTO "Product_Variants" VALUES(52,'TR-018',25);
INSERT INTO "Product_Variants" VALUES(53,'TR-018',30);
INSERT INTO "Product_Variants" VALUES(54,'TR-018',33);
INSERT INTO "Product_Variants" VALUES(55,'TR-019',25);
INSERT INTO "Product_Variants" VALUES(56,'TR-019',30);
INSERT INTO "Product_Variants" VALUES(57,'TR-019',33);
INSERT INTO "Product_Variants" VALUES(58,'TR-020',1);
INSERT INTO "Product_Variants" VALUES(59,'TR-020',15);
INSERT INTO "Product_Variants" VALUES(60,'TR-020',22);
INSERT INTO "Product_Variants" VALUES(61,'TR-021',2);
INSERT INTO "Product_Variants" VALUES(62,'TR-021',30);
INSERT INTO "Product_Variants" VALUES(63,'TR-021',33);
INSERT INTO "Product_Variants" VALUES(64,'TR-022',6);
INSERT INTO "Product_Variants" VALUES(65,'TR-022',9);
INSERT INTO "Product_Variants" VALUES(66,'TR-022',13);
INSERT INTO "Product_Variants" VALUES(67,'TR-023',8);
INSERT INTO "Product_Variants" VALUES(68,'TR-023',12);
INSERT INTO "Product_Variants" VALUES(69,'TR-023',17);
INSERT INTO "Product_Variants" VALUES(70,'TR-024',5);
INSERT INTO "Product_Variants" VALUES(71,'TR-024',7);
INSERT INTO "Product_Variants" VALUES(72,'TR-024',11);
INSERT INTO "Product_Variants" VALUES(73,'TR-025',9);
INSERT INTO "Product_Variants" VALUES(74,'TR-025',14);
INSERT INTO "Product_Variants" VALUES(75,'TR-025',18);
INSERT INTO "Product_Variants" VALUES(76,'TR-026',11);
INSERT INTO "Product_Variants" VALUES(77,'TR-026',17);
INSERT INTO "Product_Variants" VALUES(78,'TR-026',18);
INSERT INTO "Product_Variants" VALUES(79,'TR-027',6);
INSERT INTO "Product_Variants" VALUES(80,'TR-027',11);
INSERT INTO "Product_Variants" VALUES(81,'TR-027',17);
INSERT INTO "Product_Variants" VALUES(82,'TR-028',7);
INSERT INTO "Product_Variants" VALUES(83,'TR-028',12);
INSERT INTO "Product_Variants" VALUES(84,'TR-028',17);
INSERT INTO "Product_Variants" VALUES(85,'TR-029',8);
INSERT INTO "Product_Variants" VALUES(86,'TR-029',13);
INSERT INTO "Product_Variants" VALUES(87,'TR-029',18);
INSERT INTO "Product_Variants" VALUES(88,'TR-030',5);
INSERT INTO "Product_Variants" VALUES(89,'TR-030',9);
INSERT INTO "Product_Variants" VALUES(90,'TR-030',14);
INSERT INTO "Product_Variants" VALUES(91,'TR-031',11);
INSERT INTO "Product_Variants" VALUES(92,'TR-031',17);
CREATE TABLE "Products" (
	"ProductID"	TEXT NOT NULL UNIQUE,
	"SubcategoryID"	INTEGER NOT NULL,
	"ManufacturerID"	INTEGER NOT NULL,
	"ProductName"	TEXT NOT NULL,
	"Image"	TEXT,
	"Description"	TEXT,
	"Material"	TEXT,
	"CurrentPrice"	REAL NOT NULL CHECK("CurrentPrice" >= 0),
	PRIMARY KEY("ProductID"),
	FOREIGN KEY("SubcategoryID") REFERENCES "Subcategories"("SubcategoryID") ON UPDATE CASCADE ON DELETE RESTRICT,
	FOREIGN KEY("ManufacturerID") REFERENCES "Manufacturers"("ManufacturerID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "Products" VALUES('TR-001',1,4,'Рюкзак «Мох»','TR-001.png','Компактный рюкзак с округлой молнией и мягкими лямками для коротких выходов.','Полиэстер 420D, сетчатая подкладка',3490.0);
INSERT INTO "Products" VALUES('TR-002',1,5,'Рюкзак «Быстрина»','TR-002.png','Передняя эластичная шнуровка удерживает ветровку на переходе.','Нейлон 210D рипстоп, эластичный шнур',4280.0);
INSERT INTO "Products" VALUES('TR-003',1,3,'Рюкзак «Листопад»','TR-003.png','Боковые карманы для фляг и передний карман с изогнутой молнией.','Полиэстер 450D, сетка',3860.0);
INSERT INTO "Products" VALUES('TR-004',1,4,'Рюкзак «Черника»','TR-004.png','Вход в основное отделение сворачивается и фиксируется ремнём.','Полиэстер с полиуретановой пропиткой',5120.0);
INSERT INTO "Products" VALUES('TR-005',1,5,'Рюкзак «Зарница»','TR-005.png','Основное отделение открывается по периметру для удобной укладки вещей.','Нейлон 330D, полиэстер',4750.0);
INSERT INTO "Products" VALUES('TR-006',2,7,'Рюкзак «Перевал»','TR-006.png','Верхний клапан и фронтальный сетчатый карман для вещей в дороге.','Нейлон 420D, сетка',8880.0);
INSERT INTO "Products" VALUES('TR-007',2,1,'Рюкзак «Горизонт»','TR-007.png','Два объёмных боковых кармана и регулируемая спинка.','Полиэстер 600D, алюминиевые латы',12490.0);
INSERT INTO "Products" VALUES('TR-008',2,4,'Рюкзак «Лесник»','TR-008.png','Сворачиваемая горловина защищает содержимое от брызг.','Нейлон рипстоп 420D',10980.0);
INSERT INTO "Products" VALUES('TR-009',2,3,'Рюкзак «Рассвет»','TR-009.png','Клапан регулируется по высоте, на поясном ремне предусмотрены карманы.','Нейлон 500D, вспененный полиэтилен',13760.0);
INSERT INTO "Products" VALUES('TR-010',2,7,'Рюкзак «Камень»','TR-010.png','Боковые стяжки фиксируют груз, широкий пояс распределяет нагрузку.','Полиэстер 600D, алюминиевые латы',14850.0);
INSERT INTO "Products" VALUES('TR-011',5,1,'Палатка «Роща»','TR-011.png','Самонесущая полусфера с перекрёстными дугами и тамбуром.','Полиэстер 68D, дуги из алюминия',11200.0);
INSERT INTO "Products" VALUES('TR-012',5,2,'Палатка «Песчаник»','TR-012.png','Туннельная конструкция на трёх дугах с торцевым входом.','Полиэстер 75D, дуги из дюралюминия',15840.0);
INSERT INTO "Products" VALUES('TR-013',5,7,'Палатка «Седловина»','TR-013.png','Низкий купол с перекрёстными дугами и тамбуром для снаряжения.','Силиконизированный нейлон, алюминий',22490.0);
INSERT INTO "Products" VALUES('TR-014',5,6,'Палатка «Уголёк»','TR-014.png','Двухслойная полусфера с боковым тамбуром.','Полиэстер 75D, алюминий',13560.0);
INSERT INTO "Products" VALUES('TR-015',5,8,'Палатка «Слобода»','TR-015.png','Высокая кемпинговая палатка с почти вертикальными стенками.','Полиэстер 190T, стальной каркас',26900.0);
INSERT INTO "Products" VALUES('TR-016',5,1,'Палатка «Ельник»','TR-016.png','Туннельная палатка с удлинённым передним тамбуром для рюкзаков.','Нейлон 70D с пропиткой, алюминий',18700.0);
INSERT INTO "Products" VALUES('TR-017',6,2,'Тент «Жнивьё»','TR-017.png','Прямоугольное полотнище для двускатной установки между опорами.','Полиэстер рипстоп, полиуретановое покрытие',4200.0);
INSERT INTO "Products" VALUES('TR-018',6,8,'Тент «Поляна»','TR-018.png','Шестиугольный тент с усиленными точками крепления растяжек.','Нейлон 70D, стропа',5680.0);
INSERT INTO "Products" VALUES('TR-019',6,3,'Тент «Терракота»','TR-019.png','Квадратный тент с центральной петлёй можно установить домиком.','Полиэстер 210T с пропиткой',6480.0);
INSERT INTO "Products" VALUES('TR-020',6,5,'Тент «Стриж»','TR-020.png','Ромбовидное укрытие с двумя основными точками подвеса.','Силиконизированный нейлон 40D',5170.0);
INSERT INTO "Products" VALUES('TR-021',6,8,'Тент «Дюна»','TR-021.png','Широкий групповой навес на четырёх опорах.','Полиэстер 300D, стальные стойки',9820.0);
INSERT INTO "Products" VALUES('TR-022',4,6,'Спальник «Озеро»','TR-022.png','Кокон с капюшоном и поперечными секциями утеплителя.','Нейлон 40D, полиэфирное волокно',7680.0);
INSERT INTO "Products" VALUES('TR-023',4,1,'Спальник «Костёр»','TR-023.png','Тёплый кокон с диагональной стёжкой и планкой вдоль молнии.','Полиэстер рипстоп, синтетический пух',8950.0);
INSERT INTO "Products" VALUES('TR-024',4,4,'Спальник «Опушка»','TR-024.png','Прямоугольный мешок расстёгивается в одеяло.','Полиэстер 190T, полая синтетическая нить',5930.0);
INSERT INTO "Products" VALUES('TR-025',4,6,'Спальник «Сумерки»','TR-025.png','Зауженный кокон с регулируемым капюшоном и мягкой подкладкой.','Нейлон 30D, микроволокно',9280.0);
INSERT INTO "Products" VALUES('TR-026',4,3,'Спальник «Морошка»','TR-026.png','Мешок-одеяло с боковой молнией и карманом для мелочей.','Полиэстер 210T, холлофайбер',6240.0);
INSERT INTO "Products" VALUES('TR-027',3,4,'Коврик «Лишайник»','TR-027.png','Ячеистый складной коврик собирается гармошкой.','Вспененный полиэтилен',1890.0);
INSERT INTO "Products" VALUES('TR-028',3,5,'Коврик «Волна»','TR-028.png','Надувной прямоугольный коврик с поперечными камерами и клапаном.','Нейлон 40D, термополиуретан',4970.0);
INSERT INTO "Products" VALUES('TR-029',3,8,'Коврик «Глина»','TR-029.png','Самонадувающийся коврик с округлыми углами и поворотным клапаном.','Полиэстер 75D, открытоячеистая пена',5460.0);
INSERT INTO "Products" VALUES('TR-030',3,2,'Коврик «Олива»','TR-030.png','Гладкий пенополиэтиленовый коврик сворачивается в рулон.','Двухслойный вспененный полиэтилен',1320.0);
INSERT INTO "Products" VALUES('TR-031',3,6,'Коврик «Слива»',NULL,'Зауженный надувной коврик с продольными камерами.','Нейлон 30D, термополиуретан',6480.0);
CREATE TABLE "Roles" (
	"RoleID"	INTEGER NOT NULL UNIQUE,
	"Role"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("RoleID" AUTOINCREMENT)
);
INSERT INTO "Roles" VALUES(1,'Авторизованный пользователь');
INSERT INTO "Roles" VALUES(2,'Администратор');
INSERT INTO "Roles" VALUES(3,'Менеджер');
CREATE TABLE "Stock_Items" (
	"ProductVariantID"	INTEGER NOT NULL UNIQUE,
	"AvailableQuantity"	INTEGER NOT NULL DEFAULT 0 CHECK("AvailableQuantity" >= 0),
	PRIMARY KEY("ProductVariantID"),
	FOREIGN KEY("ProductVariantID") REFERENCES "Product_Variants"("ProductVariantID") ON UPDATE CASCADE ON DELETE CASCADE
);
INSERT INTO "Stock_Items" VALUES(1,0);
INSERT INTO "Stock_Items" VALUES(2,0);
INSERT INTO "Stock_Items" VALUES(3,0);
INSERT INTO "Stock_Items" VALUES(4,0);
INSERT INTO "Stock_Items" VALUES(5,1);
INSERT INTO "Stock_Items" VALUES(6,2);
INSERT INTO "Stock_Items" VALUES(7,0);
INSERT INTO "Stock_Items" VALUES(8,2);
INSERT INTO "Stock_Items" VALUES(9,1);
INSERT INTO "Stock_Items" VALUES(10,1);
INSERT INTO "Stock_Items" VALUES(11,1);
INSERT INTO "Stock_Items" VALUES(12,2);
INSERT INTO "Stock_Items" VALUES(13,1);
INSERT INTO "Stock_Items" VALUES(14,2);
INSERT INTO "Stock_Items" VALUES(15,2);
INSERT INTO "Stock_Items" VALUES(16,1);
INSERT INTO "Stock_Items" VALUES(17,2);
INSERT INTO "Stock_Items" VALUES(18,3);
INSERT INTO "Stock_Items" VALUES(19,5);
INSERT INTO "Stock_Items" VALUES(20,4);
INSERT INTO "Stock_Items" VALUES(21,2);
INSERT INTO "Stock_Items" VALUES(22,2);
INSERT INTO "Stock_Items" VALUES(23,1);
INSERT INTO "Stock_Items" VALUES(24,8);
INSERT INTO "Stock_Items" VALUES(25,3);
INSERT INTO "Stock_Items" VALUES(26,9);
INSERT INTO "Stock_Items" VALUES(27,5);
INSERT INTO "Stock_Items" VALUES(28,4);
INSERT INTO "Stock_Items" VALUES(29,7);
INSERT INTO "Stock_Items" VALUES(30,8);
INSERT INTO "Stock_Items" VALUES(31,2);
INSERT INTO "Stock_Items" VALUES(32,4);
INSERT INTO "Stock_Items" VALUES(33,6);
INSERT INTO "Stock_Items" VALUES(34,0);
INSERT INTO "Stock_Items" VALUES(35,1);
INSERT INTO "Stock_Items" VALUES(36,0);
INSERT INTO "Stock_Items" VALUES(37,8);
INSERT INTO "Stock_Items" VALUES(38,6);
INSERT INTO "Stock_Items" VALUES(39,5);
INSERT INTO "Stock_Items" VALUES(40,3);
INSERT INTO "Stock_Items" VALUES(41,1);
INSERT INTO "Stock_Items" VALUES(42,2);
INSERT INTO "Stock_Items" VALUES(43,1);
INSERT INTO "Stock_Items" VALUES(44,3);
INSERT INTO "Stock_Items" VALUES(45,2);
INSERT INTO "Stock_Items" VALUES(46,12);
INSERT INTO "Stock_Items" VALUES(47,2);
INSERT INTO "Stock_Items" VALUES(48,1);
INSERT INTO "Stock_Items" VALUES(49,4);
INSERT INTO "Stock_Items" VALUES(50,2);
INSERT INTO "Stock_Items" VALUES(51,7);
INSERT INTO "Stock_Items" VALUES(52,0);
INSERT INTO "Stock_Items" VALUES(53,2);
INSERT INTO "Stock_Items" VALUES(54,0);
INSERT INTO "Stock_Items" VALUES(55,4);
INSERT INTO "Stock_Items" VALUES(56,1);
INSERT INTO "Stock_Items" VALUES(57,7);
INSERT INTO "Stock_Items" VALUES(58,2);
INSERT INTO "Stock_Items" VALUES(59,0);
INSERT INTO "Stock_Items" VALUES(60,4);
INSERT INTO "Stock_Items" VALUES(61,3);
INSERT INTO "Stock_Items" VALUES(62,1);
INSERT INTO "Stock_Items" VALUES(63,4);
INSERT INTO "Stock_Items" VALUES(64,4);
INSERT INTO "Stock_Items" VALUES(65,5);
INSERT INTO "Stock_Items" VALUES(66,3);
INSERT INTO "Stock_Items" VALUES(67,0);
INSERT INTO "Stock_Items" VALUES(68,1);
INSERT INTO "Stock_Items" VALUES(69,3);
INSERT INTO "Stock_Items" VALUES(70,10);
INSERT INTO "Stock_Items" VALUES(71,6);
INSERT INTO "Stock_Items" VALUES(72,2);
INSERT INTO "Stock_Items" VALUES(73,1);
INSERT INTO "Stock_Items" VALUES(74,7);
INSERT INTO "Stock_Items" VALUES(75,5);
INSERT INTO "Stock_Items" VALUES(76,2);
INSERT INTO "Stock_Items" VALUES(77,1);
INSERT INTO "Stock_Items" VALUES(78,0);
INSERT INTO "Stock_Items" VALUES(79,4);
INSERT INTO "Stock_Items" VALUES(80,6);
INSERT INTO "Stock_Items" VALUES(81,2);
INSERT INTO "Stock_Items" VALUES(82,3);
INSERT INTO "Stock_Items" VALUES(83,6);
INSERT INTO "Stock_Items" VALUES(84,2);
INSERT INTO "Stock_Items" VALUES(85,2);
INSERT INTO "Stock_Items" VALUES(86,8);
INSERT INTO "Stock_Items" VALUES(87,7);
INSERT INTO "Stock_Items" VALUES(88,2);
INSERT INTO "Stock_Items" VALUES(89,9);
INSERT INTO "Stock_Items" VALUES(90,5);
INSERT INTO "Stock_Items" VALUES(91,3);
INSERT INTO "Stock_Items" VALUES(92,7);
CREATE TABLE "Subcategories" (
	"SubcategoryID"	INTEGER NOT NULL UNIQUE,
	"CategoryID"	INTEGER NOT NULL,
	"Subcategory"	TEXT NOT NULL,
	PRIMARY KEY("SubcategoryID" AUTOINCREMENT),
	UNIQUE("CategoryID","Subcategory"),
	FOREIGN KEY("CategoryID") REFERENCES "Categories"("CategoryID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "Subcategories" VALUES(1,1,'Однодневные рюкзаки');
INSERT INTO "Subcategories" VALUES(2,1,'Треккинговые рюкзаки');
INSERT INTO "Subcategories" VALUES(3,2,'Коврики');
INSERT INTO "Subcategories" VALUES(4,2,'Спальные мешки');
INSERT INTO "Subcategories" VALUES(5,3,'Палатки');
INSERT INTO "Subcategories" VALUES(6,3,'Тенты');
CREATE TABLE "Users" (
	"UserID"	INTEGER NOT NULL UNIQUE,
	"LastName"	TEXT NOT NULL,
	"FirstName"	TEXT NOT NULL,
	"MiddleName"	TEXT,
	"Login"	TEXT NOT NULL UNIQUE,
	"RoleID"	INTEGER NOT NULL,
	PRIMARY KEY("UserID" AUTOINCREMENT),
	FOREIGN KEY("RoleID") REFERENCES "Roles"("RoleID") ON UPDATE CASCADE ON DELETE RESTRICT
);
INSERT INTO "Users" VALUES(1,'Белов','Максим','Андреевич','m.belov',2);
INSERT INTO "Users" VALUES(2,'Смирнова','Алёна','Игоревна','a.smirnova',2);
INSERT INTO "Users" VALUES(3,'Ушаков','Роман','Олегович','r.ushakov',2);
INSERT INTO "Users" VALUES(4,'Громова','Тамара','Ильинична','t.gromova',2);
INSERT INTO "Users" VALUES(5,'Носова','Ольга','Павловна','o.nosova',3);
INSERT INTO "Users" VALUES(6,'Ефимов','Глеб','Петрович','g.efimov',3);
INSERT INTO "Users" VALUES(7,'Кирсанов','Вадим','Ильич','v.kirsanov',3);
INSERT INTO "Users" VALUES(8,'Миронова','Вера','Юрьевна','v.mironova',3);
INSERT INTO "Users" VALUES(9,'Мазур','Лев','Антонович','l.mazur',3);
INSERT INTO "Users" VALUES(10,'Синицына','Марина','Даниловна','m.sinitsyna',3);
INSERT INTO "Users" VALUES(11,'Чернов','Андрей','Борисович','a.chernov',3);
INSERT INTO "Users" VALUES(12,'Дроздова','Лидия','Викторовна','l.drozdova',1);
INSERT INTO "Users" VALUES(13,'Сафонов','Павел','Григорьевич','p.safonov',1);
INSERT INTO "Users" VALUES(14,'Тихонова','Анна','Дмитриевна','a.tikhonova',1);
INSERT INTO "Users" VALUES(15,'Зимин','Олег','Романович','o.zimin',1);
INSERT INTO "Users" VALUES(16,'Корнева','Инга','Олеговна','i.korneva',1);
INSERT INTO "Users" VALUES(17,'Власов','Иван','Денисович','i.vlasov',1);
INSERT INTO "Users" VALUES(18,'Горина','Ирина','Владимировна','i.gorina',1);
INSERT INTO "Users" VALUES(19,'Давыдов','Артур','Витальевич','a.davydov',1);
INSERT INTO "Users" VALUES(20,'Борисова','Нина','Сергеевна','n.borisova',1);
CREATE TABLE "Variants" (
	"VariantID"	INTEGER NOT NULL UNIQUE,
	"Variant"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("VariantID" AUTOINCREMENT)
);
INSERT INTO "Variants" VALUES(1,'1 место');
INSERT INTO "Variants" VALUES(2,'10 мест');
INSERT INTO "Variants" VALUES(3,'12 л');
INSERT INTO "Variants" VALUES(4,'15 л');
INSERT INTO "Variants" VALUES(5,'150 см');
INSERT INTO "Variants" VALUES(6,'160 см');
INSERT INTO "Variants" VALUES(7,'165 см');
INSERT INTO "Variants" VALUES(8,'170 см');
INSERT INTO "Variants" VALUES(9,'175 см');
INSERT INTO "Variants" VALUES(10,'18 л');
INSERT INTO "Variants" VALUES(11,'180 см');
INSERT INTO "Variants" VALUES(12,'185 см');
INSERT INTO "Variants" VALUES(13,'190 см');
INSERT INTO "Variants" VALUES(14,'195 см');
INSERT INTO "Variants" VALUES(15,'2 места');
INSERT INTO "Variants" VALUES(16,'20 л');
INSERT INTO "Variants" VALUES(17,'200 см');
INSERT INTO "Variants" VALUES(18,'210 см');
INSERT INTO "Variants" VALUES(19,'22 л');
INSERT INTO "Variants" VALUES(20,'25 л');
INSERT INTO "Variants" VALUES(21,'28 л');
INSERT INTO "Variants" VALUES(22,'3 места');
INSERT INTO "Variants" VALUES(23,'30 л');
INSERT INTO "Variants" VALUES(24,'35 л');
INSERT INTO "Variants" VALUES(25,'4 места');
INSERT INTO "Variants" VALUES(26,'40 л');
INSERT INTO "Variants" VALUES(27,'45 л');
INSERT INTO "Variants" VALUES(28,'5 мест');
INSERT INTO "Variants" VALUES(29,'50 л');
INSERT INTO "Variants" VALUES(30,'6 мест');
INSERT INTO "Variants" VALUES(31,'60 л');
INSERT INTO "Variants" VALUES(32,'70 л');
INSERT INTO "Variants" VALUES(33,'8 мест');
INSERT INTO "Variants" VALUES(34,'80 л');
INSERT INTO "Variants" VALUES(35,'95 л');
CREATE INDEX "idx_Users_RoleID" ON "Users"("RoleID");
CREATE INDEX "idx_Products_SubcategoryID" ON "Products"("SubcategoryID");
CREATE INDEX "idx_Products_ManufacturerID" ON "Products"("ManufacturerID");
CREATE INDEX "idx_ProductVariants_VariantID" ON "Product_Variants"("VariantID");
CREATE INDEX "idx_Orders_UserID" ON "Orders"("UserID");
CREATE INDEX "idx_OrderItems_ProductVariantID" ON "OrderItems"("ProductVariantID");
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('Roles',3);
INSERT INTO "sqlite_sequence" VALUES('Users',20);
INSERT INTO "sqlite_sequence" VALUES('Categories',3);
INSERT INTO "sqlite_sequence" VALUES('Subcategories',6);
INSERT INTO "sqlite_sequence" VALUES('Manufacturers',8);
INSERT INTO "sqlite_sequence" VALUES('Variants',35);
INSERT INTO "sqlite_sequence" VALUES('Product_Variants',92);
INSERT INTO "sqlite_sequence" VALUES('Orders',10);
INSERT INTO "sqlite_sequence" VALUES('OrderItems',30);
COMMIT;
