import random
import sqlite3
from contextlib import closing


def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    return die1, die2, die1 + die2


def insert_roll(conn):
    conn.execute(
        """
        INSERT INTO rolls (die1, die2, total)
        VALUES (?, ?, ?)
        """,
        roll_dice(),
    )


def get_rolls(conn):
    return conn.execute(
        """
        SELECT die1, die2, total
        FROM rolls
        ORDER BY id
        """
    ).fetchall()


def reset_point(conn):
    conn.execute("DELETE FROM point")
    conn.execute("INSERT INTO point (point) VALUES (0)")


def get_point():
    with closing(sqlite3.connect("craps.db")) as conn:
        point = conn.execute("SELECT point FROM point").fetchone()
        return point[0] if point else None


def determine_winner(roll_result, point):
    _, _, total = roll_result

    if point == 0:
        if total in (7, 11):
            return "You win!"
        if total in (2, 3, 12):
            return "You lose!"
        return total

    if total == point:
        return "You win!"
    if total == 7:
        return "You lose!"
    return point


if __name__ == "__main__":
    with closing(sqlite3.connect("craps.db")) as conn:
        insert_roll(conn)
        reset_point(conn)
        conn.commit()