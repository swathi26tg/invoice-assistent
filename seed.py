from database import SessionLocal
from models import Supplier, Item

db = SessionLocal()

sharma = Supplier(name="Sharma Traders", phone="9876543210")

items = [
    Item(name="A4 Paper Ream", unit="ream", quantity_in_stock=25,
         reorder_level=10, selling_price=320, supplier=sharma),
    Item(name="Blue Ball Pen", unit="pcs", quantity_in_stock=8,
         reorder_level=20, selling_price=10, supplier=sharma),
    Item(name="Spiral Binding Sheet", unit="pcs", quantity_in_stock=100,
         reorder_level=30, selling_price=5, supplier=sharma),
]

db.add(sharma)
db.add_all(items)
db.commit()
print("Sample data added!")

# Query: which items need reordering?
low = db.query(Item).filter(Item.quantity_in_stock <= Item.reorder_level).all()
for item in low:
    print(f"LOW STOCK: {item.name} ({item.quantity_in_stock} left), supplier: {item.supplier.name}")

db.close()