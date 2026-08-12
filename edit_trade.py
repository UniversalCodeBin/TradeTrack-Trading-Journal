import sqlite3

DATABASE_NAME = "trading_journal.db"


class EditTrade:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    # ------------------------------------------

    def get_trade(self, trade_id):

        self.cursor.execute("""
        SELECT *
        FROM trades
        WHERE id=?
        """, (trade_id,))

        return self.cursor.fetchone()

    # ------------------------------------------

    def list_trade(self, trade_id):

        trade = self.get_trade(trade_id)

        if trade is None:
            print("\nTrade not found.\n")
            return False

        print("\n========== CURRENT TRADE ==========\n")

        print(f"ID              : {trade[0]}")
        print(f"Date            : {trade[1]}")
        print(f"Index           : {trade[2]}")
        print(f"Trade           : {trade[3]}")
        print(f"Entry Time      : {trade[4]}")
        print(f"Strike Price    : {trade[5]}")
        print(f"Entry Strike    : {trade[6]}")
        print(f"Entry Premium   : {trade[7]}")
        print(f"ATR             : {trade[8]}")
        print(f"Stop Loss       : {trade[9]}")
        print(f"Target          : {trade[10]}")
        print(f"Exit Time       : {trade[11]}")
        print(f"Exit Premium    : {trade[12]}")
        print(f"Profit          : {trade[13]}")
        print(f"Profit %        : {trade[14]}")
        print(f"Holding Minutes : {trade[15]}")

        print("\n===================================\n")

        return True

    # ------------------------------------------

    def update_trade(self, trade_id):

        trade = self.get_trade(trade_id)

        if trade is None:
            print("\nTrade not found.\n")
            return

        print("\nPress ENTER to keep old value.\n")

        trade_date = input(f"Date [{trade[1]}] : ") or trade[1]

        index_name = input(f"Index [{trade[2]}] : ") or trade[2]

        trade_type = input(f"Trade [{trade[3]}] : ") or trade[3]

        entry_time = input(f"Entry Time [{trade[4]}] : ") or trade[4]

        strike_price = input(f"Strike Price [{trade[5]}] : ") or trade[5]

        entry_strike = input(f"Entry Strike [{trade[6]}] : ") or trade[6]

        entry_premium = input(f"Entry Premium [{trade[7]}] : ") or trade[7]

        atr = input(f"ATR [{trade[8]}] : ") or trade[8]

        stop_loss = input(f"Stop Loss [{trade[9]}] : ") or trade[9]

        target = input(f"Target [{trade[10]}] : ") or trade[10]

        exit_time = input(f"Exit Time [{trade[10]}] : ") or trade[10]

        exit_premium = input(f"Exit Premium [{trade[11]}] : ") or trade[11]

        profit = round(
            float(exit_premium) - float(entry_premium),
            2
        )

        profit_percent = round(
            (profit / float(entry_premium)) * 100,
            2
        )

        from datetime import datetime

        holding_minutes = int(
            (
                datetime.strptime(exit_time, "%H:%M")
                -
                datetime.strptime(entry_time, "%H:%M")
            ).total_seconds() / 60
        )

        self.cursor.execute("""

        UPDATE trades

        SET

        trade_date=?,
        index_name=?,
        trade_type=?,
        entry_time=?,
        strike_price=?,
        entry_strike=?,
        entry_premium=?,
        atr=?,
        stop_loss=?,
        target=?,
        exit_time=?,
        exit_premium=?,
        profit=?,
        profit_percent=?,
        holding_minutes=?

        WHERE id=?

        """,

        (

        trade_date,
        index_name.upper(),
        trade_type.upper(),
        entry_time,
        float(strike_price),
        float(entry_strike),
        float(entry_premium),
        float(atr),
        float(stop_loss),
        float(target),
        exit_time,
        float(exit_premium),
        profit,
        profit_percent,
        holding_minutes,
        trade_id

        ))

        self.conn.commit()

        print("\nTrade Updated Successfully.\n")

    # ------------------------------------------

    def close(self):

        self.conn.close()