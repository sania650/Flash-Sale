# Move to the project directory
cd flash_sale
# Create a Fresh Environment
python -m venv .venv
# Activate the virtual environment if .venv folder exists
.venv\Scripts\activate
# Re-install the Project Tools no need if virtual envi exists
pip install django djangorestframework httpx
# Start the Database Server (Django), Start the Server:
python manage.py runserver
# Keep this terminal window open. This is your "Engine"—if you close it, the API stops working. Open your browser to
 http://127.0.0.1:8000/

 The Tech Stack
- Backend
.Python 3.12: Core programming language.

.Django 5.1: Web framework for routing and security.

.Django REST Framework (DRF): To build the JSON API endpoints.

.SQLite: The relational database (SQL) storing products and orders.

- Frontend
HTML5/CSS3: Two-column "Flexbox" layout with a sticky control panel.

.JavaScript (ES6+): Uses the Fetch API and Async/Await for non-blocking UI updates.

Testing
Postman: For manual API endpoint validation.

Python Threading: Custom stress scripts to simulate 100+ concurrent buyers.

🚀 Key Features
.Real-Time Dashboard: Automatically reflects stock changes from any source (Postman, Stress Scripts, or Web UI).

.Atomic Purchases: Ensures an order is only created if stock is successfully decremented.

.Bulk Management: Administrative controls to "Restock" or "Add" products instantly via the UI.

.Collision Protection: Prevents "Double-Spend" or negative stock numbers during high-load periods.
