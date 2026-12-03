BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "categories" (
	"category_id"	INTEGER,
	"category_name"	TEXT NOT NULL UNIQUE,
	PRIMARY KEY("category_id" AUTOINCREMENT)
);
CREATE TABLE IF NOT EXISTS manufacturers (
    manufacturer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    manufacturer_name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS order_items (
    order_number INTEGER NOT NULL,
    article TEXT NOT NULL,
    variant_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    PRIMARY KEY (order_number, article, variant_id),
    FOREIGN KEY (order_number) REFERENCES orders(order_number) ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (article) REFERENCES products(article) ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (variant_id) REFERENCES variants(variant_id) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS orders (
    order_number INTEGER PRIMARY KEY,
    order_date TEXT NOT NULL,
    login TEXT NOT NULL,
    FOREIGN KEY (login) REFERENCES users(login) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS products (
    article TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    subcategory_id INTEGER NOT NULL,
    manufacturer_id INTEGER NOT NULL,
    description TEXT,
    material TEXT,
    price REAL NOT NULL,
    image TEXT,
    FOREIGN KEY (subcategory_id) REFERENCES subcategories(subcategory_id) ON UPDATE CASCADE ON DELETE RESTRICT,
    FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(manufacturer_id) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS roles (
    role_id INTEGER PRIMARY KEY AUTOINCREMENT,
    role_name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS stock_items (
    article TEXT NOT NULL,
    variant_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (article, variant_id),
    FOREIGN KEY (article) REFERENCES products(article) ON UPDATE CASCADE ON DELETE CASCADE,
    FOREIGN KEY (variant_id) REFERENCES variants(variant_id) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS subcategories (
    subcategory_id INTEGER PRIMARY KEY AUTOINCREMENT,
    subcategory_name TEXT NOT NULL UNIQUE,
    category_id INTEGER NOT NULL,
    FOREIGN KEY (category_id) REFERENCES categories(category_id) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS users (
    login TEXT PRIMARY KEY,
    last_name TEXT NOT NULL,
    first_name TEXT NOT NULL,
    middle_name TEXT,
    role_id INTEGER NOT NULL,
    FOREIGN KEY (role_id) REFERENCES roles(role_id) ON UPDATE CASCADE ON DELETE RESTRICT
);
CREATE TABLE IF NOT EXISTS variants (
    variant_id INTEGER PRIMARY KEY AUTOINCREMENT,
    variant_value TEXT NOT NULL UNIQUE
);
CREATE INDEX idx_order_items_article ON order_items(article);
CREATE INDEX idx_order_items_variant ON order_items(variant_id);
CREATE INDEX idx_orders_login ON orders(login);
CREATE INDEX idx_products_manufacturer ON products(manufacturer_id);
CREATE INDEX idx_products_subcategory ON products(subcategory_id);
CREATE INDEX idx_subcategories_category ON subcategories(category_id);
CREATE INDEX idx_users_role ON users(role_id);
COMMIT;
