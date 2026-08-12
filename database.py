import sqlite3

DATABASE_NAME = "trading_journal.db"


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DATABASE_NAME)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS trades(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            trade_date TEXT,

            index_name TEXT,

            trade_type TEXT,

            entry_time TEXT,

            strike_price REAL,

            entry_strike REAL,

            entry_premium REAL,

            atr REAL,

            stop_loss REAL,

            target REAL,

            exit_time TEXT,

            exit_premium REAL,

            profit REAL,

            profit_percent REAL,

            holding_minutes INTEGER

        )
        """)

        self.conn.commit()
        self.ensure_entry_strike_column()

    def ensure_entry_strike_column(self):

        self.cursor.execute("""
        PRAGMA table_info(trades)
        """)

        columns = [row[1] for row in self.cursor.fetchall()]

        if "entry_strike" not in columns:
            self.cursor.execute(
                "ALTER TABLE trades ADD COLUMN entry_strike REAL"
            )
            self.conn.commit()

    def add_trade(self, trade):

        self.cursor.execute("""

        INSERT INTO trades(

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
        exit_premium,
        profit,
        profit_percent,
        holding_minutes

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)

        """,

        (

        trade.trade_date,
        trade.index_name,
        trade.trade_type,
        trade.entry_time,
        trade.strike_price,
        trade.entry_strike,
        trade.entry_premium,
        trade.atr,
        trade.stop_loss,
        trade.target,
        trade.exit_time,
        trade.exit_premium,
        trade.profit,
        trade.profit_percent,
        trade.holding_minutes

        ))

        self.conn.commit()

    def get_all_trades(self):

        self.cursor.execute("""
        SELECT
            id,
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
            exit_premium,
            profit,
            profit_percent,
            holding_minutes
        FROM trades
        ORDER BY id DESC
        """)

        return self.cursor.fetchall()

    def delete_trade(self, trade_id):

        self.cursor.execute("""
        DELETE FROM trades
        WHERE id=?
        """,(trade_id,))

        self.conn.commit()

    def close(self):
        self.conn.close()