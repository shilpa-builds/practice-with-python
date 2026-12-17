import tkinter as tk
from tkinter import ttk

# Predefined DNA sequences
dna_data = {
    1: "ATGCGTACGTTAGC",
    2: "AATCGGATCCGTAA",
    3: "GCTAGCTAGGCTAA"
}

# Predefined search patterns
patterns = {
    1: "ATG",
    2: "CGGA",
    3: "GCTA",
    4: "TAA"
}

# Main window
root = tk.Tk()
root.title("DNA Sequence Matcher")
root.geometry("550x520")
root.configure(bg="#F0F4F8")

# Heading
heading = tk.Label(
    root,
    text="DNA SEQUENCE MATCHER",
    font=("Arial", 18, "bold"),
    bg="#F0F4F8",
    fg="#176B55"
)
heading.pack(pady=15)

# Instruction
instruction = tk.Label(
    root,
    text="Select a DNA sequence and a pattern to search",
    font=("Arial", 10),
    bg="#F0F4F8"
)
instruction.pack(pady=5)

# DNA sequence selection
tk.Label(
    root,
    text="Select DNA Sequence:",
    font=("Arial", 11, "bold"),
    bg="#F0F4F8"
).pack(pady=5)

sequence_box = ttk.Combobox(
    root,
    values=[
        "1 - " + dna_data[1],
        "2 - " + dna_data[2],
        "3 - " + dna_data[3]
    ],
    state="readonly",
    width=30
)

sequence_box.pack(pady=5)
sequence_box.current(0)

# Pattern selection
tk.Label(
    root,
    text="Select Search Pattern:",
    font=("Arial", 11, "bold"),
    bg="#F0F4F8"
).pack(pady=5)

pattern_box = ttk.Combobox(
    root,
    values=list(patterns.values()),
    state="readonly",
    width=30
)

pattern_box.pack(pady=5)
pattern_box.current(0)

# DNA visualization area
tk.Label(
    root,
    text="DNA Sequence Visualization:",
    font=("Arial", 11, "bold"),
    bg="#F0F4F8"
).pack(pady=10)

dna_display = tk.Text(
    root,
    height=3,
    width=40,
    font=("Courier", 15, "bold"),
    bg="white"
)

dna_display.pack(pady=5)

# Highlight matching pattern
dna_display.tag_config(
    "match",
    background="#90EE90",
    foreground="black"
)

# Result label
result_label = tk.Label(
    root,
    text="Select options and click Search",
    font=("Arial", 11, "bold"),
    bg="#F0F4F8",
    fg="#176B55"
)

result_label.pack(pady=10)


# Search function
def search_pattern():

    # Get selected DNA sequence
    choice = int(sequence_box.get()[0])

    dna = dna_data[choice]

    # Get selected pattern
    pattern = pattern_box.get()

    # Display DNA sequence
    dna_display.config(state="normal")
    dna_display.delete("1.0", tk.END)
    dna_display.insert(tk.END, dna)

    # Remove previous highlights
    dna_display.tag_remove("match", "1.0", tk.END)

    found = False
    positions = []

    # Search for pattern
    for i in range(len(dna) - len(pattern) + 1):

        if dna[i:i + len(pattern)] == pattern:

            positions.append(i + 1)
            found = True

            # Highlight matching characters
            start = "1." + str(i)
            end = "1." + str(i + len(pattern))

            dna_display.tag_add("match", start, end)

    # Display result
    if found:
        result_label.config(
            text="Pattern found at position(s): "
            + str(positions),
            fg="green"
        )

    else:
        result_label.config(
            text="Pattern not found!",
            fg="red"
        )

    dna_display.config(state="disabled")


# Search button
search_button = tk.Button(
    root,
    text="SEARCH PATTERN",
    command=search_pattern,
    font=("Arial", 11, "bold"),
    bg="#176B55",
    fg="white",
    padx=20,
    pady=8
)

search_button.pack(pady=10)

# Exit button
exit_button = tk.Button(
    root,
    text="EXIT",
    command=root.destroy,
    font=("Arial", 10),
    bg="#D9534F",
    fg="white",
    padx=20
)

exit_button.pack(pady=5)

# Run application
root.mainloop()