# db.py

import mysql.connector
import json

# =========================================
# DATABASE CONNECTION
# =========================================

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="bonker_lulu_only"
)

cursor = conn.cursor()

# =========================================
# CREATE BONKER TABLE
# =========================================

create_bonker_table = """
CREATE TABLE IF NOT EXISTS bonker_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(500),
    description LONGTEXT,
    vendor VARCHAR(255),
    price_min DECIMAL(10,2),
    price_max DECIMAL(10,2),
    images JSON,
    content LONGTEXT,
    variants JSON
)
"""

cursor.execute(create_bonker_table)

# =========================================
# CREATE LULU TABLE
# =========================================

create_lulu_table = """
CREATE TABLE IF NOT EXISTS lulu_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    image TEXT,
    name VARCHAR(500),
    price VARCHAR(100),
    us_size JSON,
    uk_size JSON
)
"""

cursor.execute(create_lulu_table)

# =========================================
# CREATE ONLY TABLE
# =========================================

create_only_table = """
CREATE TABLE IF NOT EXISTS only_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(500),
    images JSON,
    mpn VARCHAR(255),
    sku VARCHAR(255),
    url TEXT,
    price DECIMAL(10,2)
)
"""

cursor.execute(create_only_table)

# =========================================
# INSERT BONKER DATA
# =========================================

def insert_bonker(data):

    query = """
    INSERT INTO bonker_products (
        title,
        description,
        vendor,
        price_min,
        price_max,
        images,
        content,
        variants
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data.get("title"),
        data.get("description"),
        data.get("vendor"),
        data.get("price_min"),
        data.get("price_max"),
        json.dumps(data.get("images", [])),
        data.get("content"),
        json.dumps(data.get("variants", []))
    )

    cursor.execute(query, values)

    conn.commit()

    print("Bonker Data Inserted Successfully")


# =========================================
# INSERT LULU DATA
# =========================================

def insert_lulu(data):

    query = """
    INSERT INTO lulu_products (
        image,
        name,
        price,
        us_size,
        uk_size
    )
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        data.get("image"),
        data.get("name"),
        data.get("price"),
        json.dumps(data.get("us_size", [])),
        json.dumps(data.get("uk_size", []))
    )

    cursor.execute(query, values)

    conn.commit()

    print("Lulu Data Inserted Successfully")


# =========================================
# INSERT ONLY DATA
# =========================================

def insert_only(data):

    query = """
    INSERT INTO only_products (
        title,
        images,
        mpn,
        sku,
        url,
        price
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        data.get("title"),
        json.dumps(data.get("images")),
        data.get("mpn"),
        data.get("sku"),
        data.get("url"),
        data.get("price")
    )

    cursor.execute(query, values)

    conn.commit()

    print("Only Data Inserted Successfully")


# =========================================
# CLOSE CONNECTION
# =========================================

def close_connection():
    cursor.close()
    conn.close()