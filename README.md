# Internship_django_fsd

An introductory Django exercise from full-stack development training. It demonstrates three ways a view can respond to a browser request.

## Try the routes

Use the dependencies listed in `requirement.txt` and start Django from the folder containing `manage.py`.

| Route | Response |
|---|---|
| `/` | A short HTML welcome message |
| `/user/` | A JSON object containing a name |
| `/portfolio/` | A rendered personal introduction template |

`MyfirstApp/urls.py` defines the routes. `MyfirstApp/views.py` renders the portfolio template. Several links inside that template point to pages outside this exercise.
