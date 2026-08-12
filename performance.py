import sqlite3
from itertools import accumulate
from collections import defaultdict
from datetime import datetime

DATABASE_NAME = "trading_journal.db"


class Performance:

    def __init__(self):

        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()

    # ---------------------------------------------
    # Get Trades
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
    # Total Trades
    # ---------------------------------------------

    def total_trades(self):

        self.cursor.execute("""

        SELECT COUNT(*)

        FROM trades

        """)

        return self.cursor.fetchone()[0]

    # ---------------------------------------------
    # Winning Trades
    # ---------------------------------------------

    def winning_trades(self):

        self.cursor.execute("""

        SELECT COUNT(*)

        FROM trades

        WHERE profit>0

        """)

        return self.cursor.fetchone()[0]

    # ---------------------------------------------
    # Losing Trades
    # ---------------------------------------------

    def losing_trades(self):

        self.cursor.execute("""

        SELECT COUNT(*)

        FROM trades

        WHERE profit<=0

        """)

        return self.cursor.fetchone()[0]

    # ---------------------------------------------
    # Win Rate
    # ---------------------------------------------

    def win_rate(self):

        total = self.total_trades()

        if total == 0:
            return 0

        wins = self.winning_trades()

        return round((wins / total) * 100, 2)

    # ---------------------------------------------
    # Loss Rate
    # ---------------------------------------------

    def loss_rate(self):

        total = self.total_trades()

        if total == 0:
            return 0

        losses = self.losing_trades()

        return round((losses / total) * 100, 2)

    # ---------------------------------------------
    # Longest Winning Streak
    # ---------------------------------------------

    def longest_win_streak(self):

        trades = self.get_trades()

        streak = 0

        best = 0

        for trade in trades:

            if trade[2] > 0:

                streak += 1

                best = max(best, streak)

            else:

                streak = 0

        return best

    # ---------------------------------------------
    # Longest Losing Streak
    # ---------------------------------------------

    def longest_loss_streak(self):

        trades = self.get_trades()

        streak = 0

        best = 0

        for trade in trades:

            if trade[2] <= 0:

                streak += 1

                best = max(best, streak)

            else:

                streak = 0

        return best

    # ---------------------------------------------
    # Current Winning Streak
    # ---------------------------------------------

    def current_win_streak(self):

        trades = self.get_trades()

        streak = 0

        for trade in reversed(trades):

            if trade[2] > 0:

                streak += 1

            else:

                break

        return streak

    # ---------------------------------------------
    # Current Losing Streak
    # ---------------------------------------------

    def current_loss_streak(self):

        trades = self.get_trades()

        streak = 0

        for trade in reversed(trades):

            if trade[2] <= 0:

                streak += 1

            else:

                break

        return streak

    # ---------------------------------------------
    # Maximum Drawdown
    # ---------------------------------------------

    def max_drawdown(self):

        trades = self.get_trades()

        if len(trades) == 0:

            return 0

        profits = []

        for trade in trades:

            profits.append(trade[2])

        equity = list(accumulate(profits))

        peak = equity[0]

        drawdown = 0

        for value in equity:

            if value > peak:

                peak = value

            current = peak - value

            if current > drawdown:

                drawdown = current

        return round(drawdown, 2)

    # ---------------------------------------------
    # Summary
    # ---------------------------------------------

    def summary(self):

        print("\n========== PERFORMANCE ==========\n")

        print(f"Total Trades           : {self.total_trades()}")

        print(f"Winning Trades         : {self.winning_trades()}")

        print(f"Losing Trades          : {self.losing_trades()}")

        print(f"Win Rate               : {self.win_rate()}%")

        print(f"Loss Rate              : {self.loss_rate()}%")

        print()

        print(f"Longest Win Streak     : {self.longest_win_streak()}")

        print(f"Longest Loss Streak    : {self.longest_loss_streak()}")

        print(f"Current Win Streak     : {self.current_win_streak()}")

        print(f"Current Loss Streak    : {self.current_loss_streak()}")

        print()

        print(f"Maximum Drawdown       : ₹{self.max_drawdown()}")

        print("\n=================================\n")

    # ---------------------------------------------

    def close(self):

        self.conn.close()

        # ---------------------------------------------
    # Gross Profit
    # ---------------------------------------------

    def gross_profit(self):

        self.cursor.execute("""

        SELECT SUM(profit)

        FROM trades

        WHERE profit > 0

        """)

        value = self.cursor.fetchone()[0]

        return round(value if value else 0, 2)

    # ---------------------------------------------
    # Gross Loss
    # ---------------------------------------------

    def gross_loss(self):

        self.cursor.execute("""

        SELECT SUM(profit)

        FROM trades

        WHERE profit < 0

        """)

        value = self.cursor.fetchone()[0]

        if value is None:
            return 0

        return abs(round(value, 2))

    # ---------------------------------------------
    # Net Profit
    # ---------------------------------------------

    def net_profit(self):

        return round(
            self.gross_profit() - self.gross_loss(),
            2
        )

    # ---------------------------------------------
    # Average Winning Trade
    # ---------------------------------------------

    def average_win(self):

        self.cursor.execute("""

        SELECT AVG(profit)

        FROM trades

        WHERE profit > 0

        """)

        value = self.cursor.fetchone()[0]

        return round(value if value else 0, 2)

    # ---------------------------------------------
    # Average Losing Trade
    # ---------------------------------------------

    def average_loss(self):

        self.cursor.execute("""

        SELECT AVG(profit)

        FROM trades

        WHERE profit < 0

        """)

        value = self.cursor.fetchone()[0]

        if value is None:
            return 0

        return abs(round(value, 2))

    # ---------------------------------------------
    # Largest Winning Trade
    # ---------------------------------------------

    def largest_win(self):

        self.cursor.execute("""

        SELECT MAX(profit)

        FROM trades

        """)

        value = self.cursor.fetchone()[0]

        return round(value if value else 0, 2)

    # ---------------------------------------------
    # Largest Losing Trade
    # ---------------------------------------------

    def largest_loss(self):

        self.cursor.execute("""

        SELECT MIN(profit)

        FROM trades

        """)

        value = self.cursor.fetchone()[0]

        if value is None:
            return 0

        return abs(round(value, 2))

    # ---------------------------------------------
    # Profit Factor
    # ---------------------------------------------

    def profit_factor(self):

        gross_profit = self.gross_profit()

        gross_loss = self.gross_loss()

        if gross_loss == 0:

            return float("inf")

        return round(
            gross_profit / gross_loss,
            2
        )

    # ---------------------------------------------
    # Average Risk Reward Ratio
    # ---------------------------------------------

    def average_rr(self):

        avg_loss = self.average_loss()

        if avg_loss == 0:

            return 0

        return round(
            self.average_win() / avg_loss,
            2
        )

    # ---------------------------------------------
    # Expectancy
    # ---------------------------------------------

    def expectancy(self):

        win_rate = self.win_rate() / 100

        loss_rate = self.loss_rate() / 100

        avg_win = self.average_win()

        avg_loss = self.average_loss()

        expectancy = (

            (win_rate * avg_win)

            -

            (loss_rate * avg_loss)

        )

        return round(expectancy, 2)

    # ---------------------------------------------
    # Recovery Factor
    # ---------------------------------------------

    def recovery_factor(self):

        drawdown = self.max_drawdown()

        if drawdown == 0:

            return 0

        return round(

            self.net_profit()

            /

            drawdown,

            2

        )

    # ---------------------------------------------
    # Detailed Statistics
    # ---------------------------------------------

    def statistics(self):

        print("\n========== PROFIT STATISTICS ==========\n")

        print(f"Gross Profit          : ₹{self.gross_profit()}")

        print(f"Gross Loss            : ₹{self.gross_loss()}")

        print(f"Net Profit            : ₹{self.net_profit()}")

        print()

        print(f"Average Win           : ₹{self.average_win()}")

        print(f"Average Loss          : ₹{self.average_loss()}")

        print()

        print(f"Largest Win           : ₹{self.largest_win()}")

        print(f"Largest Loss          : ₹{self.largest_loss()}")

        print()

        print(f"Profit Factor         : {self.profit_factor()}")

        print(f"Average RR            : {self.average_rr()}")

        print(f"Expectancy            : ₹{self.expectancy()}")

        print(f"Recovery Factor       : {self.recovery_factor()}")

        print("\n=======================================\n")

    # ---------------------------------------------
    # Best Trading Day
    # ---------------------------------------------

    def best_trading_day(self):

        self.cursor.execute("""
        SELECT trade_date, SUM(profit)
        FROM trades
        GROUP BY trade_date
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        return max(rows, key=lambda x: x[1])

    # ---------------------------------------------
    # Worst Trading Day
    # ---------------------------------------------

    def worst_trading_day(self):

        self.cursor.execute("""
        SELECT trade_date, SUM(profit)
        FROM trades
        GROUP BY trade_date
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        return min(rows, key=lambda x: x[1])

    # ---------------------------------------------
    # Best Weekday
    # ---------------------------------------------

    def best_weekday(self):

        self.cursor.execute("""
        SELECT trade_date, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        weekday_profit = defaultdict(float)

        for date, profit in rows:

            day = datetime.strptime(
                date,
                "%d-%m-%Y"
            ).strftime("%A")

            weekday_profit[day] += profit

        return max(
            weekday_profit.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Worst Weekday
    # ---------------------------------------------

    def worst_weekday(self):

        self.cursor.execute("""
        SELECT trade_date, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        weekday_profit = defaultdict(float)

        for date, profit in rows:

            day = datetime.strptime(
                date,
                "%d-%m-%Y"
            ).strftime("%A")

            weekday_profit[day] += profit

        return min(
            weekday_profit.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Best Entry Hour
    # ---------------------------------------------

    def best_entry_hour(self):

        self.cursor.execute("""
        SELECT entry_time, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        hours = defaultdict(float)

        for entry, profit in rows:

            hour = int(entry.split(":")[0])

            hours[hour] += profit

        return max(
            hours.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Worst Entry Hour
    # ---------------------------------------------

    def worst_entry_hour(self):

        self.cursor.execute("""
        SELECT entry_time, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        hours = defaultdict(float)

        for entry, profit in rows:

            hour = int(entry.split(":")[0])

            hours[hour] += profit

        return min(
            hours.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Best Exit Hour
    # ---------------------------------------------

    def best_exit_hour(self):

        self.cursor.execute("""
        SELECT exit_time, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        hours = defaultdict(float)

        for exit_time, profit in rows:

            hour = int(exit_time.split(":")[0])

            hours[hour] += profit

        return max(
            hours.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Worst Exit Hour
    # ---------------------------------------------

    def worst_exit_hour(self):

        self.cursor.execute("""
        SELECT exit_time, profit
        FROM trades
        """)

        rows = self.cursor.fetchall()

        if len(rows) == 0:
            return None

        hours = defaultdict(float)

        for exit_time, profit in rows:

            hour = int(exit_time.split(":")[0])

            hours[hour] += profit

        return min(
            hours.items(),
            key=lambda x: x[1]
        )

    # ---------------------------------------------
    # Timing Report
    # ---------------------------------------------

    def timing_report(self):

        print("\n========== TIMING ANALYSIS ==========\n")

        best = self.best_trading_day()

        if best:
            print(f"Best Trading Day      : {best[0]} (₹{round(best[1],2)})")

        worst = self.worst_trading_day()

        if worst:
            print(f"Worst Trading Day     : {worst[0]} (₹{round(worst[1],2)})")

        print()

        best = self.best_weekday()

        if best:
            print(f"Best Weekday          : {best[0]} (₹{round(best[1],2)})")

        worst = self.worst_weekday()

        if worst:
            print(f"Worst Weekday         : {worst[0]} (₹{round(worst[1],2)})")

        print()

        best = self.best_entry_hour()

        if best:
            print(f"Best Entry Hour       : {best[0]}:00")

        worst = self.worst_entry_hour()

        if worst:
            print(f"Worst Entry Hour      : {worst[0]}:00")

        print()

        best = self.best_exit_hour()

        if best:
            print(f"Best Exit Hour        : {best[0]}:00")

        worst = self.worst_exit_hour()

        if worst:
            print(f"Worst Exit Hour       : {worst[0]}:00")

        print("\n====================================\n")

        # ---------------------------------------------
    # Trade Score (0 - 100)
    # ---------------------------------------------

    def trade_score(self):

        score = 0

        # Win Rate (40 Marks)

        win = self.win_rate()

        if win >= 70:
            score += 40
        elif win >= 60:
            score += 35
        elif win >= 50:
            score += 30
        elif win >= 40:
            score += 20
        else:
            score += 10

        # Profit Factor (30 Marks)

        pf = self.profit_factor()

        if pf >= 2:
            score += 30
        elif pf >= 1.5:
            score += 25
        elif pf >= 1.2:
            score += 20
        elif pf >= 1:
            score += 15
        else:
            score += 5

        # Recovery Factor (15 Marks)

        rf = self.recovery_factor()

        if rf >= 3:
            score += 15
        elif rf >= 2:
            score += 12
        elif rf >= 1:
            score += 8

        # Expectancy (15 Marks)

        ex = self.expectancy()

        if ex > 0:
            score += 15
        elif ex > -5:
            score += 8

        return min(score, 100)

    # ---------------------------------------------
    # Strategy Rating
    # ---------------------------------------------

    def strategy_rating(self):

        score = self.trade_score()

        if score >= 95:
            return "A+"

        elif score >= 90:
            return "A"

        elif score >= 80:
            return "B+"

        elif score >= 70:
            return "B"

        elif score >= 60:
            return "C"

        elif score >= 50:
            return "D"

        return "F"

    # ---------------------------------------------
    # Full Performance Report
    # ---------------------------------------------

    def full_report(self):

        print("\n" + "=" * 60)
        print("           TRADING PERFORMANCE REPORT")
        print("=" * 60)

        print("\nGENERAL")

        print(f"Total Trades              : {self.total_trades()}")
        print(f"Winning Trades            : {self.winning_trades()}")
        print(f"Losing Trades             : {self.losing_trades()}")

        print(f"Win Rate                  : {self.win_rate()}%")
        print(f"Loss Rate                 : {self.loss_rate()}%")

        print("\nPROFIT")

        print(f"Gross Profit              : ₹{self.gross_profit()}")
        print(f"Gross Loss                : ₹{self.gross_loss()}")
        print(f"Net Profit                : ₹{self.net_profit()}")

        print(f"Largest Win               : ₹{self.largest_win()}")
        print(f"Largest Loss              : ₹{self.largest_loss()}")

        print(f"Average Win               : ₹{self.average_win()}")
        print(f"Average Loss              : ₹{self.average_loss()}")

        print("\nRISK")

        print(f"Profit Factor             : {self.profit_factor()}")
        print(f"Average RR                : {self.average_rr()}")
        print(f"Expectancy                : ₹{self.expectancy()}")
        print(f"Recovery Factor           : {self.recovery_factor()}")
        print(f"Maximum Drawdown          : ₹{self.max_drawdown()}")

        print("\nSTREAKS")

        print(f"Longest Win Streak        : {self.longest_win_streak()}")
        print(f"Longest Loss Streak       : {self.longest_loss_streak()}")
        print(f"Current Win Streak        : {self.current_win_streak()}")
        print(f"Current Loss Streak       : {self.current_loss_streak()}")

        print("\nTIMING")

        best_day = self.best_trading_day()
        worst_day = self.worst_trading_day()

        if best_day:
            print(f"Best Trading Day          : {best_day[0]}")

        if worst_day:
            print(f"Worst Trading Day         : {worst_day[0]}")

        best_week = self.best_weekday()
        worst_week = self.worst_weekday()

        if best_week:
            print(f"Best Weekday             : {best_week[0]}")

        if worst_week:
            print(f"Worst Weekday            : {worst_week[0]}")

        best_entry = self.best_entry_hour()
        worst_entry = self.worst_entry_hour()

        if best_entry:
            print(f"Best Entry Hour          : {best_entry[0]}:00")

        if worst_entry:
            print(f"Worst Entry Hour         : {worst_entry[0]}:00")

        print("\nFINAL SCORE")

        print(f"Trade Score              : {self.trade_score()}/100")
        print(f"Strategy Rating          : {self.strategy_rating()}")

        print("=" * 60)

    # ---------------------------------------------
    # Save Report
    # ---------------------------------------------

    def save_report(self, filename="performance_report.txt"):

        import sys

        original_stdout = sys.stdout

        with open(filename, "w", encoding="utf-8") as file:

            sys.stdout = file

            self.full_report()

            sys.stdout = original_stdout

        print(f"\nReport saved as '{filename}'")