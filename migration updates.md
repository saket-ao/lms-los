Update :

config/redis_cache.conf (line 2)
config/redis_queue.conf (line 2)


cd /Users/saketprasad/Desktop/projects/lending-bench-final

source env/bin/activate

make sure the version is 3.11 :

env/bin/python --version

env/bin/python -m pip install -e apps/frappe -e apps/erpnext -e apps/lending

bench build

bench start
