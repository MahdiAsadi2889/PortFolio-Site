import jdatetime
from django import template

register = template.Library()


@register.filter
def jalali_month_year(value):
    """
    تبدیل تاریخ میلادی به شمسی با سال و ماه فارسی.
    خروجی: "بهمن 1404"
    """
    if not value:
        return ""
    # تبدیل میلادی به شمسی
    jdate = jdatetime.datetime.fromgregorian(datetime=value)

    # لیست نام ماه‌ها
    months = [
        "فروردین", "اردیبهشت", "خرداد", "تیر",
        "مرداد", "شهریور", "مهر", "آبان",
        "آذر", "دی", "بهمن", "اسفند"
    ]

    month_name = months[jdate.month - 1]
    return f"{month_name} {jdate.year}"
