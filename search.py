import sqlite3

DATABASE_NAME = "trading_journal.db"


class Search:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    def display(self, rows):

        if len(rows) == 0:
            print("\nNo trades found.\n")
            return

        for t in rows:

            print("=" * 60)

            print(f"ID              : {t[0]}")
            print(f"Date            : {t[1]}")
            print(f"Index           : {t[2]}")
            print(f"Trade           : {t[3]}")
            print(f"Entry Time      : {t[4]}")
            print(f"Strike Price    : {t[5]}")
            print(f"Entry Strike    : {t[6]}")
            print(f"Entry Premium   : ₹{t[7]}")
            print(f"ATR             : {t[8]}")
            print(f"Stop Loss       : {t[9]}")
            print(f"Target          : {t[10]}")
            print(f"Exit Time       : {t[11]}")
            print(f"Exit Premium    : ₹{t[12]}")
            print(f"Profit          : ₹{t[13]}")
            print(f"Profit %        : {t[14]}%")
            print(f"Holding Time    : {t[15]} min")

        print("=" * 60)

    # ---------------------------------

    def by_id(self, trade_id):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE id=?
        """,(trade_id,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_date(self, trade_date):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE trade_date=?
        ORDER BY entry_time
        """,(trade_date,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_index(self,index_name):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE index_name=?
        ORDER BY trade_date
        """,(index_name.upper(),))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_trade_type(self,trade_type):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE trade_type=?
        ORDER BY trade_date
        """,(trade_type.upper(),))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_strike(self,strike):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE strike_price=?
        ORDER BY trade_date
        """,(strike,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_entry_strike(self,entry_strike):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE entry_strike=?
        ORDER BY trade_date
        """,(entry_strike,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def profitable(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE profit>0
        ORDER BY profit DESC
        """)

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def losses(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE profit<=0
        ORDER BY profit
        """)

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_profit_percent(self,min_percent):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE profit_percent>=?
        ORDER BY profit_percent DESC
        """,(min_percent,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_holding_time(self,min_minutes):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE holding_minutes>=?
        ORDER BY holding_minutes DESC
        """,(min_minutes,))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def by_atr(self,min_atr,max_atr):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE atr>=?
        AND atr<=?
        ORDER BY atr
        """,(min_atr,max_atr))

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def all(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY trade_date DESC,
                 entry_time DESC
        """)

        self.display(self.cursor.fetchall())

    # ---------------------------------

    def close(self):

        self.conn.close()