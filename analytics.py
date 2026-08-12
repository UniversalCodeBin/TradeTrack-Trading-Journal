import sqlite3

DATABASE_NAME = "trading_journal.db"


class Analytics:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    def total_trades(self):
        self.cursor.execute("SELECT COUNT(*) FROM trades")
        return self.cursor.fetchone()[0]

    def winning_trades(self):
        self.cursor.execute(
            "SELECT COUNT(*) FROM trades WHERE profit > 0"
        )
        return self.cursor.fetchone()[0]

    def losing_trades(self):
        self.cursor.execute(
            "SELECT COUNT(*) FROM trades WHERE profit <= 0"
        )
        return self.cursor.fetchone()[0]

    def win_rate(self):

        total = self.total_trades()

        if total == 0:
            return 0

        wins = self.winning_trades()

        return round((wins / total) * 100, 2)

    def total_profit(self):

        self.cursor.execute(
            "SELECT SUM(profit) FROM trades"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def total_profit_percent(self):

        self.cursor.execute(
            "SELECT SUM(profit_percent) FROM trades"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def average_profit(self):

        self.cursor.execute(
            "SELECT AVG(profit) FROM trades WHERE profit>0"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def average_loss(self):

        self.cursor.execute(
            "SELECT AVG(profit) FROM trades WHERE profit<0"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def average_profit_percent(self):

        self.cursor.execute(
            "SELECT AVG(profit_percent) FROM trades WHERE profit>0"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def average_loss_percent(self):

        self.cursor.execute(
            "SELECT AVG(profit_percent) FROM trades WHERE profit<0"
        )

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def best_trade(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY profit_percent DESC
        LIMIT 1
        """)

        return self.cursor.fetchone()

    def worst_trade(self):

        self.cursor.execute("""
        SELECT *
        FROM trades
        ORDER BY profit_percent ASC
        LIMIT 1
        """)

        return self.cursor.fetchone()

    def average_holding_time(self):

        self.cursor.execute("""
        SELECT AVG(holding_minutes)
        FROM trades
        """)

        result = self.cursor.fetchone()[0]

        return round(result if result else 0, 2)

    def call_statistics(self):

        self.cursor.execute("""
        SELECT
        COUNT(*),
        SUM(profit),
        AVG(profit_percent)
        FROM trades
        WHERE trade_type='CALL'
        """)

        return self.cursor.fetchone()

    def put_statistics(self):

        self.cursor.execute("""
        SELECT
        COUNT(*),
        SUM(profit),
        AVG(profit_percent)
        FROM trades
        WHERE trade_type='PUT'
        """)

        return self.cursor.fetchone()

    def nifty_statistics(self):

        self.cursor.execute("""
        SELECT
        COUNT(*),
        SUM(profit),
        AVG(profit_percent)
        FROM trades
        WHERE index_name='NIFTY'
        """)

        return self.cursor.fetchone()

    def banknifty_statistics(self):

        self.cursor.execute("""
        SELECT
        COUNT(*),
        SUM(profit),
        AVG(profit_percent)
        FROM trades
        WHERE index_name='BANKNIFTY'
        """)

        return self.cursor.fetchone()

    def dashboard(self):

        print("\n==============================")
        print("     Trading Dashboard")
        print("==============================")

        print(f"Total Trades           : {self.total_trades()}")

        print(f"Winning Trades         : {self.winning_trades()}")

        print(f"Losing Trades          : {self.losing_trades()}")

        print(f"Win Rate               : {self.win_rate()}%")

        print(f"Total Profit           : ₹{self.total_profit()}")

        print(f"Total Profit %         : {self.total_profit_percent()}%")

        print(f"Average Profit         : ₹{self.average_profit()}")

        print(f"Average Loss           : ₹{self.average_loss()}")

        print(f"Average Profit %       : {self.average_profit_percent()}%")

        print(f"Average Loss %         : {self.average_loss_percent()}%")

        print(f"Average Holding Time   : {self.average_holding_time()} min")

        best = self.best_trade()

        if best:
            print("\nBest Trade")

            print("-------------------------")

            print(f"Date       : {best[1]}")

            print(f"Type       : {best[3]}")

            print(f"Entry Strike: {best[6]}")

            print(f"Profit %   : {best[13]}")

        worst = self.worst_trade()

        if worst:
            print("\nWorst Trade")

            print("-------------------------")

            print(f"Date       : {worst[1]}")

            print(f"Type       : {worst[3]}")

            print(f"Entry Strike: {worst[6]}")

            print(f"Profit %   : {worst[13]}")

        print("\n==============================")

    def close(self):
        self.conn.close()