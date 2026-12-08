-- 1. Гости
CREATE TABLE guests (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(255) UNIQUE
);

-- 2. Справочник типов номеров
CREATE TABLE room_types (
    id SERIAL PRIMARY KEY,
    type_name VARCHAR(50) NOT NULL,
    base_price NUMERIC(10, 2) NOT NULL
);

-- 3. Номера (со ссылкой на тип)
CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,
    room_number VARCHAR(10) NOT NULL,
    room_type_id INT REFERENCES room_types(id),
    price_per_night NUMERIC(10, 2) NOT NULL
);

-- 4. Брони
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    guest_id INT REFERENCES guests(id),
    room_id INT REFERENCES rooms(id),
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    total_price NUMERIC(10, 2) NOT NULL
);

-- Данные

-- Типы номеров
INSERT INTO room_types (type_name, base_price) VALUES 
('Стандарт', 3000.00),
('Люкс', 8000.00),
('Эконом', 2000.00);

-- Гости
INSERT INTO guests (full_name, phone, email) VALUES 
('Марина', '+79001112233', 'marina@mail.ru'),
('Евгений', '+79004444444', 'evgen@mail.ru'),
('Саша', '+79005555555', 'sasha@mail.ru');

-- Номера (1=Стандарт, 2=Люкс, 3=Эконом)
INSERT INTO rooms (room_number, room_type_id, price_per_night) VALUES 
('101', 1, 3000.00), 
('102', 1, 3000.00), 
('103', 2, 8000.00), 
('104', 3, 2000.00);

-- Брони
INSERT INTO bookings (guest_id, room_id, check_in_date, check_out_date, total_price) VALUES 
(1, 1, '2026-12-10', '2026-12-15', 15000.00),
(2, 3, '2026-12-12', '2026-12-14', 16000.00),
(3, 4, '2026-11-01', '2026-11-05', 8000.00);
