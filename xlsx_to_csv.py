from pathlib import Path
import pandas as pd

DATA = Path("data")
OUT  = Path("csv_out")
OUT.mkdir(exist_ok=True)

r = lambda n: pd.read_excel(DATA / f"{n}_import.xlsx")
users_raw, products_raw = r("Users"), r("Products")
stock_raw, orders_raw  = r("Stock_Items"), r("Orders")
variants_raw           = r("Variants")

roles = (users_raw["Роль"].drop_duplicates().sort_values()
         .rename("role_name").reset_index(drop=True)
         .rename_axis("role_id").reset_index())
roles["role_id"] += 1

cats = (products_raw["Категория"].drop_duplicates().sort_values()
        .rename("category_name").reset_index(drop=True)
        .rename_axis("category_id").reset_index())
cats["category_id"] += 1

subs = (products_raw[["Категория", "Подкатегория"]].drop_duplicates()
        .rename(columns={"Категория": "category_name",
                         "Подкатегория": "subcategory_name"})
        .merge(cats, on="category_name")
        [["subcategory_name", "category_id"]]
        .sort_values("subcategory_name").reset_index(drop=True)
        .rename_axis("subcategory_id").reset_index())
subs["subcategory_id"] += 1

mans = (products_raw["Производитель"].drop_duplicates().sort_values()
        .rename("manufacturer_name").reset_index(drop=True)
        .rename_axis("manufacturer_id").reset_index())
mans["manufacturer_id"] += 1

variants = (variants_raw["Исполнение"].drop_duplicates()
            .rename("variant_value").reset_index(drop=True)
            .rename_axis("variant_id").reset_index())
variants["variant_id"] += 1

users = (users_raw.rename(columns={"Фамилия": "last_name", "Имя": "first_name",
                                   "Отчество": "middle_name", "Логин": "login",
                                   "Роль": "role_name"})
         .merge(roles, on="role_name")
         [["login", "last_name", "first_name", "middle_name", "role_id"]])

prods = (products_raw.rename(columns={"Артикул": "article",
                                      "Наименование товара": "product_name",
                                      "Изображение": "image",
                                      "Описание": "description",
                                      "Материал": "material",
                                      "Цена": "price"})
         .merge(subs, left_on="Подкатегория", right_on="subcategory_name")
         .merge(mans, left_on="Производитель", right_on="manufacturer_name")
         [["article", "product_name", "subcategory_id", "manufacturer_id",
           "description", "material", "price", "image"]])

stock = stock_raw.rename(columns={"Наименование товара": "product_name",
                                  "Исполнение": "variant_value",
                                  "Количество доступное для заказа": "quantity"})
stock_items = (stock.merge(prods[["article", "product_name"]], on="product_name", how="left")
               .merge(variants, on="variant_value", how="left")
               [["article", "variant_id", "quantity"]])
assert stock_items[["article", "variant_id"]].notna().all().all(), "не сматчилась строка склада"

users["fio"] = users["last_name"] + " " + users["first_name"] + " " + users["middle_name"]

orders = (orders_raw[["Номер заказа", "Дата заказа", "ФИО"]].drop_duplicates()
          .rename(columns={"Номер заказа": "order_number",
                           "Дата заказа": "order_date", "ФИО": "fio"})
          .merge(users[["login", "fio"]], on="fio", how="left")
          [["order_number", "order_date", "login"]])
assert orders["login"].notna().all(), "не сматчился пользователь в заказе"

oi = orders_raw.rename(columns={"Номер заказа": "order_number",
                                "Наименование товара": "product_name",
                                "Исполнение": "variant_value",
                                "Количество": "quantity",
                                "Цена за единицу": "unit_price"})
order_items = (oi.merge(prods[["article", "product_name"]], on="product_name", how="left")
               .merge(variants, on="variant_value", how="left")
               [["order_number", "article", "variant_id", "quantity", "unit_price"]])
assert order_items[["article", "variant_id"]].notna().all().all(), "не сматчилась строка заказа"

tables = {
    "roles":         roles,
    "users":         users,
    "categories":    cats,
    "subcategories": subs,
    "manufacturers": mans,
    "products":      prods,
    "variants":      variants,
    "stock_items":   stock_items,
    "orders":        orders,
    "order_items":   order_items,
}

for name, df in tables.items():
    df.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8-sig")
    print(f"{name:15s} {len(df):>4d} строк × {len(df.columns)} колонок  → csv_out/{name}.csv")