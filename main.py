# main.py
from pyloganalyze import main

if __name__ == "__main__":
    import sys
    sys.argv = ["pyloganalyze.py", "C:/Users/Daria/postgres/log/postgresql-2026-03-14_111727.log"]
    main()