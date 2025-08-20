
## installing dependencies
```
pip install -r req.txt
python3 app.py
```
To run celery(in a linux based system)

```
 celery -A app.celery worker --loglevel=INFO  -B
```