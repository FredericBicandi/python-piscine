ROOT := ..
PY   := python3
EXS  := 0 1 2 3 4 5

export MPLBACKEND := Agg
export PYTHONWARNINGS := ignore

.PHONY: test_all clean flake8 doc $(addprefix test_ex_,$(EXS))

test_all:
	$(PY) -m unittest discover -s . -v

$(addprefix test_ex_,$(EXS)): test_ex_%:
	$(PY) -m unittest test_ex0$* -v

clean:
	find $(ROOT) -type d -name __pycache__ -prune -exec rm -rf {} +

flake8:
	$(PY) -m flake8 $(ROOT) --exclude .venv,venv,__pycache__,.git

doc:
	$(PY) doc.py
