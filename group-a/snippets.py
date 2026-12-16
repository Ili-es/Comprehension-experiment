"""Code comprehension study - Group A.

Read only. Do not run, test, copy or change this file.
For each snippet, work out the value of result_N and report it in the Answer form.
"""


# ---------- Snippet 1 ----------
# What is the value of result_1?

def count_passing_students(grades, pass_mark):
    passing_count = 0
    best_grade = 0
    for student_grade in grades:
        if student_grade >= pass_mark:
            passing_count += 1
            if student_grade > best_grade:
                best_grade = student_grade
    return passing_count * 10 + best_grade

result_1 = count_passing_students([12, 7, 15, 10, 9, 18, 10], 10)


# ---------- Snippet 2 ----------
# What is the value of result_2?

def ct(p, q, dt):
    tp = 0
    for i in range(len(p)):
        lp = p[i] * q[i]
        if lp > dt:
            lp = lp - 5
        tp += lp
    return tp

result_2 = ct([4, 10, 3, 8], [5, 1, 2, 3], 15)


# ---------- Snippet 3 ----------
# What is the value of result_3?

def longest_warm_streak(temperatures, warm_limit):
    current_streak = 0
    longest_streak = 0
    for temperature in temperatures:
        if temperature > warm_limit:
            current_streak += 1
            if current_streak > longest_streak:
                longest_streak = current_streak
        else:
            current_streak = 0
    return longest_streak

result_3 = longest_warm_streak([21, 25, 26, 19, 27, 28, 30, 22, 29], 24)


# ---------- Snippet 4 ----------
# What is the value of result_4?

def at(sb, tr, of):
    b = sb
    fp = 0
    for a in tr:
        b = b + a
        if b < 0:
            b = b - of
            fp += 1
    return b - fp

result_4 = at(20, [-15, -10, 30, -40, 5], 3)


# ---------- Snippet 5 ----------
# What is the value of result_5?

def parking_fee(hours_parked, hourly_rate, daily_cap):
    total_fee = 0
    for day_hours in hours_parked:
        day_fee = day_hours * hourly_rate
        if day_fee > daily_cap:
            day_fee = daily_cap
        total_fee += day_fee
    if len(hours_parked) >= 3:
        total_fee = total_fee - hourly_rate
    return total_fee

result_5 = parking_fee([2, 9, 4], 3, 20)


# ---------- Snippet 6 ----------
# What is the value of result_6?

def itr(sl, ms, ra):
    ot = 0
    io = 0
    for s in sl:
        if s < ms:
            mu = ms - s
            ot += mu + ra
            io += 1
    return ot + io

result_6 = itr([8, 2, 5, 0, 6], 6, 4)


# ---------- Snippet 7 ----------
# What is the value of result_7?

def most_common_long_word(words, minimum_length):
    word_counts = {}
    for word in words:
        if len(word) >= minimum_length:
            word_counts[word] = word_counts.get(word, 0) + 1
    best_word = ""
    best_count = 0
    for word, count in word_counts.items():
        if count > best_count:
            best_word = word
            best_count = count
    return best_word + str(best_count)

result_7 = most_common_long_word(["tree", "sun", "river", "tree", "sky", "river", "river", "moon"], 4)


# ---------- Snippet 8 ----------
# What is the value of result_8?

def bm(m):
    tm = 0
    pe = 0
    for st, et in m:
        if st < pe:
            st = pe
        if et > st:
            tm += et - st
        if et > pe:
            pe = et
    return tm

result_8 = bm([(0, 30), (20, 50), (60, 90), (70, 80)])
