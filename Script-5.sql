
-- гости
CREATE TABLE guests (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    email VARCHAR(255) UNIQUE
);

--  тип номера
CREATE TABLE room_types (
    id SERIAL PRIMARY KEY,
    type_name VARCHAR(50) NOT NULL,
    base_price NUMERIC(10, 2) NOT NULL
);

-- сами номера
CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,
    room_number VARCHAR(10) NOT NULL,
    room_type_id INT REFERENCES room_types(id), 
    price_per_night NUMERIC(10, 2) NOT NULL
);

-- бронь
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    guest_id INT REFERENCES guests(id),
    room_id INT REFERENCES rooms(id),
    check_in_date DATE NOT NULL,
    check_out_date DATE NOT NULL,
    total_price NUMERIC(10, 2) NOT NULL
);
