import streamlit as st
import psycopg2
import pandas as pd
from datetime import date, timedelta
import os
from dotenv import load_dotenv

# Загружаем настройки из .env
load_dotenv()

st.set_page_config(page_title="Отель Мечты", page_icon="🏨", layout="wide")
st.title("🏨 Система управления отелем")

# Функция подключения к базе
def get_connection():
    return psycopg2.connect(
          host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME")
    )

# --- БОКОВАЯ ПАНЕЛЬ: БРОНИРОВАНИЕ ---
st.sidebar.header("Новое бронирование")

conn = get_connection()
guests_df = pd.read_sql("SELECT id, full_name FROM guests", conn)
rooms_df = pd.read_sql("SELECT id, room_number, price_per_night FROM rooms", conn)
conn.close()

guest = st.sidebar.selectbox("Выберите гостя", guests_df['full_name'])
room = st.sidebar.selectbox("Выберите номер", rooms_df['room_number'])

check_in = st.sidebar.date_input("Дата заезда", date.today())
check_out = st.sidebar.date_input("Дата выезда", date.today() + timedelta(days=1))

if st.sidebar.button("Забронировать"):
    guest_id = int(guests_df[guests_df['full_name'] == guest]['id'].values[0])
    room_id = int(rooms_df[rooms_df['room_number'] == room]['id'].values[0])
    price = float(rooms_df[rooms_df['room_number'] == room]['price_per_night'].values[0])
    
    nights = (check_out - check_in).days
    if nights <= 0:
        st.sidebar.error("Дата выезда должна быть позже даты заезда!")
    else:
        total_price = nights * price
        
        # --- ПРОВЕРКА НА ЗАНЯТОСТЬ (ДОБАВИЛ ЭТУ ЛОГИКУ) ---
        conn = get_connection()
        cursor = conn.cursor()
        
        # Ищем пересечения дат для этого номера
        check_query = """
            SELECT COUNT(*) FROM bookings 
            WHERE room_id = %s 
            AND (check_in_date, check_out_date) OVERLAPS (%s::date, %s::date)
        """
        cursor.execute(check_query, (room_id, check_in, check_out))
        is_booked = cursor.fetchone()[0] > 0

        if is_booked:
            st.sidebar.error("Этот номер уже занят на выбранные даты!")
        else:
            try:
                cursor.execute(
                    "INSERT INTO bookings (guest_id, room_id, check_in_date, check_out_date, total_price) VALUES (%s, %s, %s, %s, %s)",
                    (guest_id, room_id, check_in, check_out, total_price)
                )
                conn.commit()
                st.sidebar.success(f"Успешно! {nights} ночей. Сумма: {total_price} руб.")
            except Exception as e:
                st.sidebar.error(f"Ошибка: {e}")
            finally:
                cursor.close()
                conn.close()
                
# --- ОСНОВНАЯ ЧАСТЬ ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("📋 Последние брони")
    conn = get_connection()
    query = """
        SELECT b.id, g.full_name AS "Гость", r.room_number AS "Номер", 
               b.check_in_date AS "Заезд", b.check_out_date AS "Выезд", b.total_price AS "Сумма"
        FROM bookings b
        JOIN guests g ON b.guest_id = g.id
        JOIN rooms r ON b.room_id = r.id
        ORDER BY b.id DESC
    """
    bookings_df = pd.read_sql(query, conn)
    conn.close()
    st.dataframe(bookings_df, use_container_width=True)

with col2:
    st.subheader("📊 Выручка по номерам")
    conn = get_connection()
    chart_query = """
        SELECT r.room_number AS "Номер", SUM(b.total_price) AS "Выручка"
        FROM bookings b
        JOIN rooms r ON b.room_id = r.id
        GROUP BY r.room_number
        ORDER BY "Выручка" DESC
    """
    chart_df = pd.read_sql(chart_query, conn)
    conn.close()
    st.bar_chart(chart_df.set_index("Номер"))