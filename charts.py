import sqlite3
import matplotlib.pyplot as plt
from itertools import accumulate
from collections import OrderedDict, defaultdict
from datetime import datetime

DATABASE_NAME = "trading_journal.db"


class Charts:

    def __init__(self):

        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    # ---------------------------------------------

    def close(self):

        self.conn.close()

    # ---------------------------------------------

    def get_trades(self):

        self.cursor.execute("""

        SELECT

        id,
        trade_date,
        profit,
        profit_percent,
        holding_minutes,
        trade_type,
        index_name,
        atr

        FROM trades

        ORDER BY id

        """)

        return self.cursor.fetchall()

    # ---------------------------------------------

    def equity_curve(self):

        trades = self.get_trades()

        if len(trades) == 0:

            print("No Trades Found.")

            return

        x = []
        profits = []

        for t in trades:

            x.append(t[0])

            profits.append(t[2])

        equity = list(accumulate(profits))

        plt.figure(figsize=(12,6))

        plt.plot(
            x,
            equity,
            linewidth=2
        )

        plt.title("Equity Curve")

        plt.xlabel("Trade Number")

        plt.ylabel("Cumulative Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------

    def cumulative_profit_percentage(self):

        trades = self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        x=[]

        perc=[]

        for t in trades:

            x.append(t[0])

            perc.append(t[3])

        cumulative=list(accumulate(perc))

        plt.figure(figsize=(12,6))

        plt.plot(
            x,
            cumulative,
            linewidth=2
        )

        plt.title("Cumulative Profit Percentage")

        plt.xlabel("Trade Number")

        plt.ylabel("Profit %")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------

    def profit_per_trade(self):

        trades=self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        x=[]

        y=[]

        for t in trades:

            x.append(t[0])

            y.append(t[2])

        plt.figure(figsize=(12,6))

        plt.bar(
            x,
            y
        )

        plt.title("Profit Per Trade")

        plt.xlabel("Trade")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------

    def profit_percentage_per_trade(self):

        trades=self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        x=[]

        y=[]

        for t in trades:

            x.append(t[0])

            y.append(t[3])

        plt.figure(figsize=(12,6))

        plt.bar(
            x,
            y
        )

        plt.title("Profit Percentage Per Trade")

        plt.xlabel("Trade")

        plt.ylabel("Profit %")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------

    def holding_time_chart(self):

        trades=self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        x=[]

        y=[]

        for t in trades:

            x.append(t[0])

            y.append(t[4])

        plt.figure(figsize=(12,6))

        plt.plot(
            x,
            y,
            marker="o"
        )

        plt.title("Holding Time")

        plt.xlabel("Trade")

        plt.ylabel("Minutes")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

        # ---------------------------------------------
    # Win vs Loss Pie Chart
    # ---------------------------------------------

    def win_loss_pie(self):

        self.cursor.execute("""
        SELECT COUNT(*)
        FROM trades
        WHERE profit > 0
        """)

        wins = self.cursor.fetchone()[0]

        self.cursor.execute("""
        SELECT COUNT(*)
        FROM trades
        WHERE profit <= 0
        """)

        losses = self.cursor.fetchone()[0]

        if wins == 0 and losses == 0:

            print("No Trades Found.")
            return

        plt.figure(figsize=(7,7))

        plt.pie(
            [wins, losses],
            labels=["Winning Trades", "Losing Trades"],
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Win vs Loss")

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # CALL vs PUT Trades
    # ---------------------------------------------

    def call_vs_put(self):

        self.cursor.execute("""

        SELECT

        trade_type,
        COUNT(*)

        FROM trades

        GROUP BY trade_type

        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:

            print("No Trades Found.")

            return

        labels = []

        values = []

        for row in rows:

            labels.append(row[0])

            values.append(row[1])

        plt.figure(figsize=(8,6))

        plt.bar(
            labels,
            values
        )

        plt.title("CALL vs PUT Trades")

        plt.xlabel("Trade Type")

        plt.ylabel("Number of Trades")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # CALL vs PUT Profit
    # ---------------------------------------------

    def call_vs_put_profit(self):

        self.cursor.execute("""

        SELECT

        trade_type,
        SUM(profit)

        FROM trades

        GROUP BY trade_type

        """)

        rows = self.cursor.fetchall()

        if len(rows)==0:

            print("No Trades Found.")

            return

        labels=[]

        values=[]

        for row in rows:

            labels.append(row[0])

            values.append(row[1])

        plt.figure(figsize=(8,6))

        plt.bar(
            labels,
            values
        )

        plt.title("Profit by Trade Type")

        plt.xlabel("Trade")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # NIFTY vs BANKNIFTY Trades
    # ---------------------------------------------

    def index_distribution(self):

        self.cursor.execute("""

        SELECT

        index_name,
        COUNT(*)

        FROM trades

        GROUP BY index_name

        """)

        rows=self.cursor.fetchall()

        if len(rows)==0:

            print("No Trades Found.")

            return

        labels=[]

        values=[]

        for row in rows:

            labels.append(row[0])

            values.append(row[1])

        plt.figure(figsize=(8,6))

        plt.bar(
            labels,
            values
        )

        plt.title("Index Distribution")

        plt.xlabel("Index")

        plt.ylabel("Trades")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Index Profit
    # ---------------------------------------------

    def index_profit(self):

        self.cursor.execute("""

        SELECT

        index_name,
        SUM(profit)

        FROM trades

        GROUP BY index_name

        """)

        rows=self.cursor.fetchall()

        if len(rows)==0:

            print("No Trades Found.")

            return

        labels=[]

        values=[]

        for row in rows:

            labels.append(row[0])

            values.append(row[1])

        plt.figure(figsize=(8,6))

        plt.bar(
            labels,
            values
        )

        plt.title("Profit by Index")

        plt.xlabel("Index")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # ATR Distribution
    # ---------------------------------------------

    def atr_distribution(self):

        trades=self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        atr=[]

        for t in trades:

            atr.append(t[7])

        plt.figure(figsize=(10,6))

        plt.hist(
            atr,
            bins=10
        )

        plt.title("ATR Distribution")

        plt.xlabel("ATR")

        plt.ylabel("Frequency")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # ATR vs Profit Scatter
    # ---------------------------------------------

    def atr_vs_profit(self):

        trades=self.get_trades()

        if len(trades)==0:

            print("No Trades Found.")

            return

        atr=[]

        profit=[]

        for t in trades:

            atr.append(t[7])

            profit.append(t[2])

        plt.figure(figsize=(10,6))

        plt.scatter(
            atr,
            profit
        )

        plt.title("ATR vs Profit")

        plt.xlabel("ATR")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Daily Profit Chart
    # ---------------------------------------------

    def daily_profit_chart(self):

        self.cursor.execute("""
        SELECT trade_date, SUM(profit)
        FROM trades
        GROUP BY trade_date
        ORDER BY trade_date
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            print("No Trades Found.")
            return

        dates = []
        profits = []

        for row in rows:
            dates.append(row[0])
            profits.append(row[1])

        plt.figure(figsize=(12,6))

        plt.plot(
            dates,
            profits,
            marker="o",
            linewidth=2
        )

        plt.title("Daily Profit")

        plt.xlabel("Date")

        plt.ylabel("Profit")

        plt.xticks(rotation=45)

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Monthly Profit Chart
    # ---------------------------------------------

    def monthly_profit_chart(self):

        self.cursor.execute("""
        SELECT trade_date, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:

            print("No Trades Found.")

            return

        monthly = defaultdict(float)

        for date, profit in rows:

            month = datetime.strptime(
                date,
                "%d-%m-%Y"
            ).strftime("%b-%Y")

            monthly[month] += profit

        labels = list(monthly.keys())

        values = list(monthly.values())

        plt.figure(figsize=(12,6))

        plt.bar(
            labels,
            values
        )

        plt.title("Monthly Profit")

        plt.xlabel("Month")

        plt.ylabel("Profit")

        plt.xticks(rotation=45)

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Weekday Analysis
    # ---------------------------------------------

    def weekday_analysis(self):

        self.cursor.execute("""
        SELECT trade_date, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:

            print("No Trades Found.")

            return

        weekday_profit = OrderedDict()

        names = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday"
        ]

        for n in names:

            weekday_profit[n] = 0

        for date, profit in rows:

            day = datetime.strptime(
                date,
                "%d-%m-%Y"
            ).strftime("%A")

            if day in weekday_profit:

                weekday_profit[day] += profit

        plt.figure(figsize=(10,6))

        plt.bar(
            list(weekday_profit.keys()),
            list(weekday_profit.values())
        )

        plt.title("Profit by Weekday")

        plt.xlabel("Weekday")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Holding Time vs Profit
    # ---------------------------------------------

    def holding_time_vs_profit(self):

        trades = self.get_trades()

        if len(trades) == 0:

            print("No Trades Found.")

            return

        holding = []

        profit = []

        for t in trades:

            holding.append(t[4])

            profit.append(t[2])

        plt.figure(figsize=(10,6))

        plt.scatter(
            holding,
            profit
        )

        plt.title("Holding Time vs Profit")

        plt.xlabel("Holding Time (Minutes)")

        plt.ylabel("Profit")

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ---------------------------------------------
    # Save Current Chart
    # ---------------------------------------------

    def save_chart(self, filename):

        plt.tight_layout()

        plt.savefig(
            filename,
            dpi=300
        )

        print(f"Saved as {filename}")

    # ---------------------------------------------
    # Close All Charts
    # ---------------------------------------------

    def close_all(self):

        plt.close("all")