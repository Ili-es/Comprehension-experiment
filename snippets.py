"""Code comprehension study - Group B.

Read only. Do not run, test, copy or change this file.
For each snippet, work out the value of result_N and report it in the Answer form.
"""


# ---------- Snippet 1 ----------
# What is the value of result_1?

def cps(g, pm):
    pc = 0
    bg = 0
    for sg in g:
        if sg >= pm:
            pc += 1
            if sg > bg:
                bg = sg
    return pc * 10 + bg

result_1 = cps([12, 7, 15, 10, 9, 18, 10], 10)


# ---------- Snippet 2 ----------
# What is the value of result_2?

def cart_total(prices, quantities, discount_threshold):
    total_price = 0
    for index in range(len(prices)):
        line_price = prices[index] * quantities[index]
        if line_price > discount_threshold:
            line_price = line_price - 5
        total_price += line_price
    return total_price

result_2 = cart_total([4, 10, 3, 8], [5, 1, 2, 3], 15)


# ---------- Snippet 3 ----------
# What is the value of result_3?

def lws(t, wl):
    cs = 0
    ls = 0
    for x in t:
        if x > wl:
            cs += 1
            if cs > ls:
                ls = cs
        else:
            cs = 0
    return ls

result_3 = lws([21, 25, 26, 19, 27, 28, 30, 22, 29], 24)


# ---------- Snippet 4 ----------
# What is the value of result_4?

def apply_transactions(start_balance, transactions, overdraft_fee):
    balance = start_balance
    fees_paid = 0
    for amount in transactions:
        balance = balance + amount
        if balance < 0:
            balance = balance - overdraft_fee
            fees_paid += 1
    return balance - fees_paid

result_4 = apply_transactions(20, [-15, -10, 30, -40, 5], 3)


# ---------- Snippet 5 ----------
# What is the value of result_5?

def pf(hp, hr, dc):
    tf = 0
    for dh in hp:
        df = dh * hr
        if df > dc:
            df = dc
        tf += df
    if len(hp) >= 3:
        tf = tf - hr
    return tf

result_5 = pf([2, 9, 4], 3, 20)


# ---------- Snippet 6 ----------
# What is the value of result_6?

def items_to_reorder(stock_levels, minimum_stock, reorder_amount):
    order_total = 0
    items_ordered = 0
    for stock in stock_levels:
        if stock < minimum_stock:
            missing_units = minimum_stock - stock
            order_total += missing_units + reorder_amount
            items_ordered += 1
    return order_total + items_ordered

result_6 = items_to_reorder([8, 2, 5, 0, 6], 6, 4)


# ---------- Snippet 7 ----------
# What is the value of result_7?

def mclw(w, ml):
    wc = {}
    for x in w:
        if len(x) >= ml:
            wc[x] = wc.get(x, 0) + 1
    bw = ""
    bc = 0
    for x, c in wc.items():
        if c > bc:
            bw = x
            bc = c
    return bw + str(bc)

result_7 = mclw(["tree", "sun", "river", "tree", "sky", "river", "river", "moon"], 4)


# ---------- Snippet 8 ----------
# What is the value of result_8?

def busy_minutes(meetings):
    total_minutes = 0
    previous_end = 0
    for start_time, end_time in meetings:
        if start_time < previous_end:
            start_time = previous_end
        if end_time > start_time:
            total_minutes += end_time - start_time
        if end_time > previous_end:
            previous_end = end_time
    return total_minutes

result_8 = busy_minutes([(0, 30), (20, 50), (60, 90), (70, 80)])
