# This module contains functions for inserting data into tables
# Package: table_logic
# Carter Johnson
# 5/11/2026


import sqlite3

def insert_customer(conn, customer):
    sql = '''INSERT INTO customers(
        customer_id, name, state) 
        VALUES(?, ?, ?)'''
    
    cur = conn.cursor()

    cur.execute(sql, customer)
    
    conn.commit()
    
    # get the id of the last inserted row
    return cur.lastrowid


def insert_order(conn, order):
    sql = '''INSERT INTO orders(
        order_id, order_date, amount, customer_id) 
        VALUES(?, ?, ?, ?)'''
    
    cur = conn.cursor()

    cur.execute(sql, order)
    
    conn.commit()
    
    # get the id of the last inserted row
    return cur.lastrowid


