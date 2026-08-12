from database import Database
from trade import Trade
from analytics import Analytics
from reports import Reports
from search import Search
from edit_trade import EditTrade
from charts import Charts
from performance import Performance

db = Database()
analytics = Analytics()
reports = Reports()
search = Search()
editor = EditTrade()
charts = Charts()
performance = Performance()


# =====================================================
# ADD TRADE
# =====================================================

def add_trade():

    print("\n========== ADD TRADE ==========\n")

    trade_date = input("Date (DD-MM-YYYY): ")

    index_name = input("Index (NIFTY/BANKNIFTY): ").upper()

    trade_type = input("Trade (CALL/PUT): ").upper()

    entry_time = input("Entry Time (HH:MM): ")

    strike_price = float(input("Strike Price: "))

    entry_strike = float(input("Entry Strike: "))

    entry_premium = float(input("Entry Premium: "))

    atr = float(input("ATR: "))

    stop_loss = float(input("Stop Loss: "))

    target = float(input("Target: "))

    exit_time = input("Exit Time (HH:MM): ")

    exit_premium = float(input("Exit Premium: "))

    trade = Trade(

        trade_date,
        index_name,
        trade_type,
        entry_time,
        strike_price,
        entry_strike,
        entry_premium,
        atr,
        stop_loss,
        target,
        exit_time,
        exit_premium

    )

    db.add_trade(trade)

    print("\nTrade Saved Successfully.\n")

    trade.summary()


# =====================================================
# VIEW ALL TRADES
# =====================================================

def view_trades():

    trades = db.get_all_trades()

    if len(trades) == 0:

        print("\nNo Trades Found.\n")

        return

    print("\n========== ALL TRADES ==========\n")

    for t in trades:

        print(f"""
ID               : {t[0]}
Date             : {t[1]}
Index            : {t[2]}
Trade            : {t[3]}
Entry Time       : {t[4]}
Strike Price     : {t[5]}
Entry Strike     : {t[6]}
Entry Premium    : ₹{t[7]}
ATR              : {t[8]}
Stop Loss        : {t[9]}
Target           : {t[10]}
Exit Time        : {t[11]}
Exit Premium     : ₹{t[12]}
Profit           : ₹{t[13]}
Profit %         : {t[14]}%
Holding Time     : {t[15]} min
---------------------------------------------
""")


# =====================================================
# DELETE TRADE
# =====================================================

def delete_trade():

    trade_id = int(input("\nTrade ID : "))

    db.delete_trade(trade_id)

    print("\nTrade Deleted Successfully.\n")


# =====================================================
# EDIT TRADE
# =====================================================

def edit_trade():

    trade_id = int(input("\nTrade ID : "))

    if editor.list_trade(trade_id):

        editor.update_trade(trade_id)


# =====================================================
# DASHBOARD
# =====================================================

def dashboard():

    print("\n===================================")
    print("        TRADING JOURNAL")
    print("===================================")

    print(f"Total Trades       : {analytics.total_trades()}")
    print(f"Winning Trades     : {analytics.winning_trades()}")
    print(f"Losing Trades      : {analytics.losing_trades()}")

    print(f"Win Rate           : {analytics.win_rate()}%")

    print(f"Total Profit       : ₹{analytics.total_profit()}")

    print(f"Average Profit     : ₹{analytics.average_profit()}")

    print(f"Average Loss       : ₹{analytics.average_loss()}")

    print("===================================\n")

# =====================================================
# SEARCH MENU
# =====================================================

def search_menu():

    while True:

        print("""

============== SEARCH ==============

1. Search by ID

2. Search by Date

3. Search by Index

4. Search by Trade Type

5. Search by Strike Price

6. Search by Entry Strike

7. Profitable Trades

8. Loss Trades

9. Profit % Filter

10. Holding Time Filter

11. ATR Filter

12. View All

0. Back

====================================

""")

        choice = input("Choice : ")

        if choice == "1":

            trade_id = int(input("Trade ID : "))

            search.by_id(trade_id)

        elif choice == "2":

            trade_date = input("Date (DD-MM-YYYY) : ")

            search.by_date(trade_date)

        elif choice == "3":

            index_name = input("Index : ")

            search.by_index(index_name)

        elif choice == "4":

            trade_type = input("Trade (CALL/PUT) : ")

            search.by_trade_type(trade_type)

        elif choice == "5":

            strike = float(input("Strike Price : "))

            search.by_strike(strike)

        elif choice == "6":

            entry_strike = float(input("Entry Strike : "))

            search.by_entry_strike(entry_strike)

        elif choice == "7":

            search.profitable()

        elif choice == "8":

            search.losses()

        elif choice == "9":

            percent = float(input("Minimum Profit % : "))

            search.by_profit_percent(percent)

        elif choice == "10":

            minutes = int(input("Minimum Holding Time : "))

            search.by_holding_time(minutes)

        elif choice == "11":

            minimum = float(input("Minimum ATR : "))

            maximum = float(input("Maximum ATR : "))

            search.by_atr(minimum, maximum)

        elif choice == "12":

            search.all()

        elif choice == "0":

            break

        else:

            print("Invalid Choice")


# =====================================================
# REPORT MENU
# =====================================================

def reports_menu():

    while True:

        print("""

============== REPORTS ==============

1. Daily Report

2. Monthly Report

3. Overall Report

4. Best Trade

5. Worst Trade

0. Back

=====================================

""")

        choice = input("Choice : ")

        if choice == "1":

            trade_date = input("Date (DD-MM-YYYY) : ")

            reports.daily_report(trade_date)

        elif choice == "2":

            month = int(input("Month : "))

            year = int(input("Year : "))

            reports.monthly_report(month, year)

        elif choice == "3":

            reports.overall_report()

        elif choice == "4":

            reports.best_trade()

        elif choice == "5":

            reports.worst_trade()

        elif choice == "0":

            break

        else:

            print("Invalid Choice")


# =====================================================
# ANALYTICS MENU
# =====================================================

def analytics_menu():

    while True:

        print("""

============= ANALYTICS =============

1. Dashboard

2. Detailed Analytics

0. Back

=====================================

""")

        choice = input("Choice : ")

        if choice == "1":

            dashboard()

        elif choice == "2":

            analytics.dashboard()

        elif choice == "0":

            break

        else:

            print("Invalid Choice")

# =====================================================
# CHARTS MENU
# =====================================================

def charts_menu():

    while True:

        print("""

================ CHARTS ================

1. Equity Curve

2. Cumulative Profit %

3. Profit Per Trade

4. Profit % Per Trade

5. Holding Time

6. Win vs Loss

7. CALL vs PUT

8. CALL vs PUT Profit

9. Index Distribution

10. Index Profit

11. ATR Distribution

12. ATR vs Profit

13. Daily Profit

14. Monthly Profit

15. Weekday Analysis

16. Holding Time vs Profit

0. Back

========================================

""")

        choice = input("Choice : ")

        if choice == "1":
            charts.equity_curve()

        elif choice == "2":
            charts.cumulative_profit_percentage()

        elif choice == "3":
            charts.profit_per_trade()

        elif choice == "4":
            charts.profit_percentage_per_trade()

        elif choice == "5":
            charts.holding_time_chart()

        elif choice == "6":
            charts.win_loss_pie()

        elif choice == "7":
            charts.call_vs_put()

        elif choice == "8":
            charts.call_vs_put_profit()

        elif choice == "9":
            charts.index_distribution()

        elif choice == "10":
            charts.index_profit()

        elif choice == "11":
            charts.atr_distribution()

        elif choice == "12":
            charts.atr_vs_profit()

        elif choice == "13":
            charts.daily_profit_chart()

        elif choice == "14":
            charts.monthly_profit_chart()

        elif choice == "15":
            charts.weekday_analysis()

        elif choice == "16":
            charts.holding_time_vs_profit()

        elif choice == "0":
            break

        else:
            print("Invalid Choice")


# =====================================================
# PERFORMANCE MENU
# =====================================================

def performance_menu():

    while True:

        print("""

============= PERFORMANCE =============

1. Performance Summary

2. Profit Statistics

3. Timing Analysis

4. Full Report

5. Save Report

0. Back

=======================================

""")

        choice = input("Choice : ")

        if choice == "1":

            performance.summary()

        elif choice == "2":

            performance.statistics()

        elif choice == "3":

            performance.timing_report()

        elif choice == "4":

            performance.full_report()

        elif choice == "5":

            filename = input(
                "Filename [performance_report.txt]: "
            ).strip()

            if filename == "":
                filename = "performance_report.txt"

            performance.save_report(filename)

        elif choice == "0":

            break

        else:

            print("Invalid Choice")


# =====================================================
# MAIN MENU
# =====================================================

def menu():

    while True:

        print("""

==================================================

            TRADING JOURNAL

==================================================

1. Dashboard

2. Add Trade

3. View Trades

4. Edit Trade

5. Delete Trade

6. Search

7. Reports

8. Analytics

9. Charts

10. Performance

0. Exit

==================================================

""")

        choice = input("Choice : ")

        if choice == "1":

            dashboard()

        elif choice == "2":

            add_trade()

        elif choice == "3":

            view_trades()

        elif choice == "4":

            edit_trade()

        elif choice == "5":

            delete_trade()

        elif choice == "6":

            search_menu()

        elif choice == "7":

            reports_menu()

        elif choice == "8":

            analytics_menu()

        elif choice == "9":

            charts_menu()

        elif choice == "10":

            performance_menu()

        elif choice == "0":

            print("\nSaving and Closing...")

            db.close()
            analytics.close()
            reports.close()
            search.close()
            editor.close()
            charts.close()
            performance.close()

            print("Goodbye!\n")

            break

        else:

            print("Invalid Choice.")


# =====================================================
# ENTRY POINT
# =====================================================

if __name__ == "__main__":

    menu()