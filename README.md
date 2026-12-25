# DTI CoursePortal

DTI412 Lab Assignment 2: Django core architecture, MVT pattern and dynamic request handling.

```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```

| Route | Page |
| --- | --- |
| `/` | Homepage with course metrics |
| `/courses/` | Course cards; `?q=` searches title and code |
| `/courses/<id>/` | Syllabus detail, 404 for unknown IDs |
| `/inquiry/` | Inquiry form with server-side validation |

Run the tests with `python manage.py test`.
