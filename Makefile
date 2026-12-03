.PHONY: install seed test run-backend run-frontend e2e

install:
	pip install -r backend/requirements.txt
	cd frontend && npm install

seed:
	python scripts/seed_demo.py

e2e:
	python scripts/run_e2e_test.py

test:
	pytest backend/tests

run-backend:
	uvicorn backend.app.main:app --reload --port 8000

run-frontend:
	cd frontend && npm run dev
