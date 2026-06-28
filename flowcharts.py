def generate_er_diagram():

    mermaid = """
erDiagram

CUSTOMERS ||--o{ ORDERS : places
PRODUCTS ||--o{ ORDERS : contains

CUSTOMERS {
    int customer_id PK
    string name
    string email
    string city
}

PRODUCTS {
    int product_id PK
    string product_name
    string category
    float price
}

ORDERS {
    int order_id PK
    int customer_id FK
    int product_id FK
    int quantity
    string order_date
}
"""

    return mermaid