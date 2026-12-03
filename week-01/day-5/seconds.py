def split_seconds(total):
    days = total // 86400
    remain = total % 86400

    hours = remain // 3600
    mins = (remain % 3600) // 60
    sec = remain % 60

    return f"{days} days, {hours:02d}:{mins:02d}:{sec:02d}"