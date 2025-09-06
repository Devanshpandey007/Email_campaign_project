# Campaign Manager

A Django-based web application for managing email campaigns and subscribers, featuring campaign creation, subscriber management, and bulk email sending via Mailgun.

---

## Features

- **Manage Subscribers:** Add, view, activate/deactivate subscribers.
- **Create Campaigns:** Compose and send HTML email campaigns.
- **Bulk Email Sending:** Send campaigns to all active subscribers using Mailgun.
- **Modern UI:** Responsive interface built with Tailwind CSS.
- **API Endpoints:** RESTful endpoints for subscribers and campaigns.

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd email_campaign
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On Mac/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root of your project and add your Mailgun API key:

```
API_KEY=your-mailgun-api-key
```

### 5. Apply Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

---

## Usage

- Visit `http://localhost:8000/` to access the home page.
- Use the navigation bar to switch between **Manage Subscribers** and **Create Campaign**.
- Add subscribers and create campaigns using the web UI.
- All emails are sent via Mailgun to active subscribers.

---

## Project Structure

```
campaign_project/
├── campaign_app/
│   ├── templates/
│   │   ├── index.html
│   │   ├── subscribersScreen.html
│   │   ├── mailTemplate.html
│   │   └── baseTemplate.html
│   ├── emailConfig/
│   │   └── mailgunConfig.py
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   └── urls.py
├── campaign_project/
│   └── urls.py
├── manage.py
└── requirements.txt
```

---

## API Endpoints

- `/subscribers/` — List and add subscribers (GET, POST)
- `/subscribers/<int:pk>/` — Update subscriber status (PATCH)
- `/send-mail/` — Send campaign emails (POST)
- `/subscribers-screen/` — Manage subscribers UI
- `/send-mail-screen/` — Create campaign UI

---

## Configuration

- **Mailgun:** Set your Mailgun API key in `.env`.
- **Templates:** All HTML templates are in `campaign_app/templates/`.

---

## License

MIT License

---

## Credits

- Devansh Pandey ([https://x.com/Hey_verse](https://x.com/Hey_verse))