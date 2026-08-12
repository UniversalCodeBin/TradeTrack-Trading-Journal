from datetime import datetime


class Trade:

    def __init__(self,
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
                 exit_premium):

        self.trade_date = trade_date
        self.index_name = index_name.upper()
        self.trade_type = trade_type.upper()

        self.entry_time = entry_time
        self.exit_time = exit_time

        self.strike_price = float(strike_price)
        self.entry_strike = float(entry_strike)

        self.entry_premium = float(entry_premium)
        self.exit_premium = float(exit_premium)

        self.atr = float(atr)

        self.stop_loss = float(stop_loss)
        self.target = float(target)

        self.profit = self.calculate_profit()

        self.profit_percent = self.calculate_profit_percent()

        self.holding_minutes = self.calculate_holding_time()


    def calculate_profit(self):

        return round(
            self.exit_premium - self.entry_premium,
            2
        )


    def calculate_profit_percent(self):

        return round(
            (self.profit / self.entry_premium) * 100,
            2
        )


    def calculate_holding_time(self):

        entry = datetime.strptime(
            self.entry_time,
            "%H:%M"
        )

        exit = datetime.strptime(
            self.exit_time,
            "%H:%M"
        )

        minutes = int(
            (exit - entry).total_seconds() / 60
        )

        return minutes


    def is_profit(self):

        return self.profit > 0


    def summary(self):

        print("\n========== Trade Summary ==========\n")

        print(f"Date               : {self.trade_date}")
        print(f"Index              : {self.index_name}")
        print(f"Trade              : {self.trade_type}")

        print(f"Entry Time         : {self.entry_time}")
        print(f"Exit Time          : {self.exit_time}")

        print(f"Strike Price       : {self.strike_price}")
        print(f"Entry Strike       : {self.entry_strike}")

        print(f"Entry Premium      : ₹{self.entry_premium}")
        print(f"Exit Premium       : ₹{self.exit_premium}")

        print(f"ATR                : {self.atr}")

        print(f"Stop Loss          : {self.stop_loss}")
        print(f"Target             : {self.target}")

        print("-----------------------------------")

        print(f"Profit             : ₹{self.profit}")

        print(f"Profit %           : {self.profit_percent}%")

        print(f"Holding Time       : {self.holding_minutes} min")

        print("-----------------------------------")

        if self.is_profit():
            print("Result             : PROFIT ✅")
        else:
            print("Result             : LOSS ❌")

        print("\n===================================\n")