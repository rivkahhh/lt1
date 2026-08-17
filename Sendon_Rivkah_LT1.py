notebooks = float(int(input("Number of notebooks? ")))

box = float(int(input("How many fit in one box? ")))

print(f"There are {notebooks} notebooks and {box} fit in a box.")

box_items = notebooks
notebooks__in_box = int(notebooks-(notebooks/box))
remaining = int(notebooks - notebooks__in_box)
number_of_boxes = float(notebooks/box)

leftover = box-box_items

if notebooks<box:
    print(f"Box is not full. There is/are {leftover} space/s left.")
elif notebooks==box:
    print("Box is full. There are no spaces left. All notebooks are accounted for.")
elif notebooks>box:
    print(f"Box is full. There is/are {notebooks__in_box} notebooks in a box. There are {remaining} notebooks in separate containers.")