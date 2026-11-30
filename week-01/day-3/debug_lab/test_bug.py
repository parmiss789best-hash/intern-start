KEYWORDS = {
    'complaint': ['شکایت', 'ناراضی', 'افتضاح', 'بد بود', 'پس بدیم'],
    'price': ['قیمت', 'چنده', 'چند', 'چند است', 'تخفیف'],
    'booking': ['نوبت', 'رزرو', 'وقت بگیرم'],
    'hours': ['ساعت کاری', 'باز است', 'اجازه', 'تعطیل'] }

ORDER = ['complaint', 'price', 'booking', 'hours']


# wrong version that will give us bugs
#def intent_guess(msg):
    #for category in ORDER:
        #for keyword in KEYWORDS[category]:
            #if keyword in msg:
                #return category
    #return 'other' 
def intent_guess(msg):
    msg = msg.replace('ي', 'ی').replace('ك', 'ک').strip()

    for category in ORDER:
        for keyword in KEYWORDS[category]:
            keyword = keyword.replace('ي', 'ی').replace('ك', 'ک')

            if keyword in msg:
                return category

    return 'other'

#test

print(intent_guess("از خریدم ناراضی هستم"))
print(intent_guess("قیمت محصول چنده؟"))
print(intent_guess("می‌خوام نوبت بگیرم"))
print(intent_guess("سلام، وقت بخیر"))