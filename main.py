import tkinter as tk
from pathlib import Path
from tkinter import simpledialog, ttk, LabelFrame

import logic


def load_dice_images(root):
    dice_dir = Path(__file__).resolve().parent / "images" / "Dice"
    filenames = ("one", "two", "three", "four", "five", "six")
    images = {}
    max_size = 64

    for value, filename in enumerate(filenames, start=1):
        image_path = dice_dir / f"{filename}.png"
        image = tk.PhotoImage(master=root, file=str(image_path))

        largest_side = max(image.width(), image.height())
        scale = (largest_side + max_size - 1) // max_size

        if scale > 1:
            image = image.subsample(scale, scale)

        images[value] = image

    return images


def create_fields(root, label_style):
    frame = tk.Frame(root, bg="green")
    frame.pack(pady=20)
    frame.columnconfigure(1, minsize=72)

    displays = []

    for row, label_text in enumerate(("Die 1:", "Die 2:", "Total:", "Point:")):
        frame.rowconfigure(row, minsize=72 if row < 2 else 36)

        label = tk.Label(frame, text=label_text, **label_style)
        label.grid(row=row, column=0, sticky="w", padx=(0, 12))

        display = tk.Label(frame, text="*", **label_style)
        display.grid(row=row, column=1, sticky="w")
        displays.append(display)

    return tuple(displays)


def main():
    root = tk.Tk()
    root.title("Tkinter Craps")
    root.geometry("600x500")
    root.configure(bg="green")

    label_style = {
        "bg": "green",
        "fg": "white",
        "font": ("Helvetica", 14, "bold"),
    }

    dice_images = load_dice_images(root)
    die1_display, die2_display, total_display, point_display = create_fields(
        root, label_style
    )

    point = 0
    wager = None
    running_total = 0

    status_label = tk.Label(
        root,
        text="Click Roll Dice to place your wager.",
        **label_style,
    )
    wager_frame = tk.LabelFrame(
        root,
        text="Game Status",
        bg="light green",
        fg="black",
        font=("Helvetica", 12, "bold"),
        padx=10,
        pady=5,
    )
    wager_frame.pack(pady=10, padx=20, fill="x")

    wager_label_style = {**label_style, "bg": "light green", "fg": "black"}

    wager_label = tk.Label(
        wager_frame, text="Current Wager: *", **wager_label_style
    )
    wager_label.pack(pady=5)

    wager_result_label = tk.Label(
        wager_frame, text="Wager Result: *", **wager_label_style
    )
    wager_result_label.pack(pady=5)

    running_total_label = tk.Label(
        wager_frame, text="Running Total: $0", **wager_label_style
    )
    running_total_label.pack(pady=5)
    def on_roll():
        nonlocal point, wager, running_total

        if wager is None:
            wager = simpledialog.askinteger(
                "Place Your Bet",
                "Enter your wager amount ($1–$1,000):",
                parent=root,
                minvalue=1,
                maxvalue=1000,
            )
            if wager is None:
                return

            wager_label.config(text=f"Current Wager: ${wager:,}")

        roll_result = logic.roll_dice()
        die1, die2, total = roll_result

        die1_display.config(image=dice_images[die1], text="")
        die2_display.config(image=dice_images[die2], text="")
        total_display.config(text=str(total))

        result = logic.determine_winner(roll_result, point)

        if isinstance(result, str):
            status_label.config(text=result)

            if result == "You win!":
                running_total += wager
                wager_result_label.config(text=f"Winnings: +${wager:,}")
            else:
                running_total -= wager
                wager_result_label.config(text=f"Loss: -${wager:,}")

            if running_total < 0:
                total_text = f"-${abs(running_total):,}"
            elif running_total > 0:
                total_text = f"+${running_total:,}"
            else:
                total_text = "$0"

            running_total_label.config(text=f"Running Total: {total_text}")
            roll_button.config(state="disabled")
            new_round_button.config(state="normal")
            return

        point = result
        point_display.config(text=str(point))
        status_label.config(text=f"Roll {point} to win or 7 to lose.")

    def new_round():
        nonlocal point, wager

        point = 0
        wager = None

        for display in (die1_display, die2_display, total_display, point_display):
            display.config(image="", text="*")

        wager_label.config(text="Current Wager: *")
        wager_result_label.config(text="Wager Result: *")
        status_label.config(text="Click Roll Dice to place your wager.")
        roll_button.config(state="normal")
        new_round_button.config(state="disabled")

    roll_button = ttk.Button(root, text="Roll Dice", command=on_roll)
    roll_button.pack(pady=5)

    new_round_button = ttk.Button(
        root,
        text="New Round",
        command=new_round,
        state="disabled",
    )
    new_round_button.pack(pady=5)

    root.mainloop()


if __name__ == "__main__":
    main()