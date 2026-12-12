set -eu
python tickets.py
python claims.py
python workflow.py
python cache_lab.py
python solution.py
python -m unittest -v
python evaluate.py
if python evaluate.py --break; then
  echo '故障未被发现'
  exit 1
else
  test "$?" = 1
fi
python evaluate.py
