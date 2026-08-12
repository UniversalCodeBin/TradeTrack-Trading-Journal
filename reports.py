import sqlite3

DATABASE_NAME = "trading_journal.db"


class Reports:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    # -----------------------------
    # Daily Report
    # -----------------------------

    def daily_report(self, trade_date):

        self.cursor.execute("""
        SELECT
            trade_date,
            COUNT(*),
            SUM(profit),
            AVG(profit_percent),
            AVG(entry_strike)
        FROM trades
        WHERE trade_date=?
        GROUP BY trade_date
        """, (trade_date,))

        row = self.cursor.fetchone()

        if row is None:
            print("\nNo trades found.\n")
            return

        print("\n==============================")
        print("       DAILY REPORT")
        print("==============================")

        print(f"Date              : {row[0]}")
        print(f"Total Trades      : {row[1]}")
        print(f"Total Profit      : ₹{round(row[2],2)}")
        print(f"Average Profit %  : {round(row[3],2)}%")
        print(f"Average Entry Strike : {round(row[4],2)}")

        print("\nTrade Details\n")

        self.cursor.execute("""
        SELECT
            id,
            trade_type,
            entry_time,
            strike_price,
            entry_strike,
            exit_time,
            profit,
            profit_percent
        FROM trades
        WHERE trade_date=?
        ORDER BY entry_time
        """, (trade_date,))

        trades = self.cursor.fetchall()

        for t in trades:

            print("----------------------------------")

            print(f"Trade ID        : {t[0]}")
            print(f"Trade           : {t[1]}")
            print(f"Entry Time      : {t[2]}")
            print(f"Strike Price    : {t[3]}")
            print(f"Entry Strike    : {t[4]}")
            print(f"Exit Time       : {t[5]}")
            print(f"Profit          : ₹{t[6]}")
            print(f"Profit %        : {t[7]}%")

        print("----------------------------------")

    # -----------------------------
    # Monthly Report
    # -----------------------------

    def monthly_report(self, month, year):

        pattern = f"%-{month:02d}-{year}"

        self.cursor.execute("""
        SELECT
            COUNT(*),
            SUM(profit),
            AVG(profit_percent),
            AVG(entry_strike)
        FROM trades
        WHERE trade_date LIKE ?
        """, (pattern,))

        row = self.cursor.fetchone()

        if row[0] == 0:

            print("\nNo trades found.\n")

            return

        print("\n==============================")
        print("      MONTHLY REPORT")
        print("==============================")

        print(f"Month             : {month:02d}-{year}")

        print(f"Trades            : {row[0]}")

        print(f"Profit            : ₹{round(row[1],2)}")

        print(f"Average Profit %  : {round(row[2],2)}%")
        print(f"Average Entry Strike : {round(row[3],2)}")

        print("\nTrade Summary\n")

        self.cursor.execute("""
        SELECT
            trade_date,
            COUNT(*),
            SUM(profit),
            AVG(profit_percent),
            AVG(entry_strike)
        FROM trades
        WHERE trade_date LIKE ?
        GROUP BY trade_date
        ORDER BY trade_date
        """, (pattern,))

        rows = self.cursor.fetchall()

        for r in rows:

            print("----------------------------------")

            print(f"Date          : {r[0]}")
            print(f"Trades        : {r[1]}")
            print(f"Profit        : ₹{round(r[2],2)}")
            print(f"Average %     : {round(r[3],2)}%")
            print(f"Average Entry Strike : {round(r[4],2)}")

        print("----------------------------------")

    # -----------------------------
    # Overall Report
    # -----------------------------

    def overall_report(self):

        self.cursor.execute("""
        SELECT
            COUNT(*),
            SUM(profit),
            AVG(profit_percent),
            AVG(holding_minutes),
            AVG(entry_strike)
        FROM trades
        """)

        row = self.cursor.fetchone()

        if row[0] == 0:

            print("\nNo trades found.\n")

            return

        print("\n==============================")
        print("      OVERALL REPORT")
        print("==============================")

        print(f"Total Trades          : {row[0]}")
        print(f"Total Profit          : ₹{round(row[1],2)}")
        print(f"Average Profit %      : {round(row[2],2)}%")
        print(f"Average Holding Time  : {round(row[3],2)} min")
        print(f"Average Entry Strike  : {round(row[4],2)}")

        self.cursor.execute("""
        SELECT
            COUNT(*)
        FROM trades
        WHERE profit>0
        """)

        wins = self.cursor.fetchone()[0]

        losses = row[0] - wins

        print(f"Winning Trades        : {wins}")
        print(f"Losing Trades         : {losses}")

        print(f"Win Rate              : {round((wins/row[0])*100,2)}%")

        print("==============================")

    # -----------------------------
    # Best Trade
    # -----------------------------

    def best_trade(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY profit_percent DESC
        LIMIT 1
        """)

        row = self.cursor.fetchone()

        if row is None:
            return

        print("\n=========== BEST TRADE ===========")

        print(f"Date             : {row[1]}")
        print(f"Index            : {row[2]}")
        print(f"Trade            : {row[3]}")
        print(f"Entry Strike     : {row[6]}")
        print(f"Profit           : ₹{row[13]}")
        print(f"Profit %         : {row[14]}%")

    # -----------------------------
    # Worst Trade
    # -----------------------------

    def worst_trade(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY profit_percent ASC
        LIMIT 1
        """)

        row = self.cursor.fetchone()

        if row is None:
            return

        print("\n=========== WORST TRADE ===========")

        print(f"Date             : {row[1]}")
        print(f"Index            : {row[2]}")
        print(f"Trade            : {row[3]}")
        print(f"Entry Strike     : {row[6]}")
        print(f"Profit           : ₹{row[13]}")
        print(f"Profit %         : {row[14]}%")

    # -----------------------------

    def close(self):
        self.conn.close()