# Finance Data Processing & Access Control API

A high-performance backend API built for managing financial records with strict Role-Based Access Control (RBAC). Built with Django REST Framework and PostgreSQL.

## Architecture & Design Decisions
* **Custom User Model:** Implemented a custom user model at the foundation to natively support `ADMIN`, `ANALYST`, and `VIEWER` roles.
* **RBAC Middleware:** Custom DRF Permission classes ensure that Viewers cannot access raw data, and Analysts have strict read-only access.
* **Database Optimization:** * Used `DecimalField` for all currency values to prevent floating-point inaccuracies.
    * Applied database-level indexing on `date` and `user` columns to ensure rapid querying for dashboard analytics.
* **Optimized Aggregation:** The dashboard summary endpoints utilize PostgreSQL-level aggregation (`Sum`) via the Django ORM, preventing heavy data loads in Python memory.
* **Stateless Security:** JWT authentication implemented for scalable API interactions.

##  Local Setup Instructions

1. **Clone the repository:**
   \`\`\`bash
   git clone <your-repo-url>
   cd finance_dashboard
   \`\`\`

2. **Set up the virtual environment:**
   \`\`\`bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   \`\`\`

3. **Configure the Database (PostgreSQL):**
   Create a database named `zorvyn_finance` in Postgres.
   Create a `.env` file in the root directory with the following variables:
   \`\`\`env
   SECRET_KEY=your_secret_key
   DB_NAME=zorvyn_finance
   DB_USER=postgres
   DB_PASS=your_password
   \`\`\`

4. **Run Migrations & Start Server:**
   \`\`\`bash
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   \`\`\`
