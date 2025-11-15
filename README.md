```shell
chmod +x run.sh
```

```shell
./run.sh
```

OR 

## 1. Create a Python Virtual Environment
```shell
python3 -m venv venv
```

## 2. Activate the Virtual Environment
```shell
source venv/bin/activate
```

## 3. Install Requirements
```shell
pip install -r requirements.txt
```

## 4. Run the app
```shell
uvicorn main:app --reload --port 1243
```