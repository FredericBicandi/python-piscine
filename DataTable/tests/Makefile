ROOT := ..
PY   := python3
EXS  := 0 1 2 3

.PHONY: test_all clean flake8 $(addprefix test_ex_,$(EXS))

# report only: no output, no plot windows
test_all:
	$(PY) -m unittest discover -s . -v

$(addprefix test_ex_,$(EXS)): test_ex_%:
	SHOW=1 $(PY) -m unittest test_ex0$* -v

clean:
	find $(ROOT) -type d -name __pycache__ -prune -exec rm -rf {} +

flake8:
	$(PY) -m flake8 $(ROOT) --exclude .venv,venv,__pycache__,.git
