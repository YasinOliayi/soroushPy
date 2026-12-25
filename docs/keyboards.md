# Keyboards & Buttons

در `soroushpy` برای ساخت کیبوردهای درون‌خطی (Inline)، کیبوردهای معمولی (Reply) و حذف آن‌ها از کلاس‌های زیر استفاده می‌شود.

---

## **Inline Keyboard**

### **InlineButton**

نماینده یک دکمه درون‌خطی در پیام.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| text | `str` | **اجباری** - متن نمایشی دکمه. |
| url | `str \| None` | **اختیاری** - لینک بازشونده با کلیک روی دکمه. مقدار پیش‌فرض `None` است. |
| callback_data | `str \| None` | **اختیاری** - داده ارسالی هنگام کلیک روی دکمه. مقدار پیش‌فرض `None` است. |

---

### **InlineRow**

یک ردیف از دکمه‌های درون‌خطی.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| buttons | `List[InlineButton]` | **اجباری** - لیست دکمه‌های موجود در ردیف. |

---

### **InlineKeypad**

ساختار کامل کیبورد درون‌خطی متشکل از چند ردیف.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| rows | `List[InlineRow]` | **اجباری** - لیست ردیف‌های کیبورد. |

---

> **بخش دوم— Reply Keyboard**: این بخش به معرفی کلاس‌های مربوط به کیبوردهای استاندارد اختصاص دارد که در محیط گفت‌وگوی کاربر نمایش داده می‌شوند.

| ویژگی | Inline Keyboard | Reply Keyboard |
|---|---|---|
| محل نمایش | چسبیده به پیام | پایین صفحه چت |
| کلاس‌ها | `InlineButton`, `InlineRow`, `InlineKeypad` | `Button`, `KeypadRow`, `Keypad` |
| امکانات اضافی | `url`, `callback_data` | `request_contact`, `request_location`, `resize`, `one_time`, `input_field_placeholder` |

---

## **Reply Keyboard**

### **Button**

نماینده یک دکمه در کیبورد استاندارد.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| text | `str` | **اجباری** - متن نمایشی دکمه. |
| request_contact | `bool` | **اختیاری** - درخواست اشتراک‌گذاری شماره تماس. مقدار پیش‌فرض `False` است. |
| request_location | `bool` | **اختیاری** - درخواست اشتراک‌گذاری موقعیت مکانی. مقدار پیش‌فرض `False` است. |

---

### **KeypadRow**

یک ردیف از دکمه‌های استاندارد.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| buttons | `List[Button]` | **اجباری** - لیست دکمه‌های ردیف. |

---

### **Keypad**

ساختار کامل کیبورد استاندارد با تنظیمات نمایش و placeholder.

| پارامتر | نوع | توضیحات |
|---------|-----|---------|
| rows | `List[KeypadRow]` | **اجباری** - لیست ردیف‌های کیبورد. |
| one_time | `bool` | **اختیاری** - بسته شدن خودکار کیبورد پس از اولین استفاده. مقدار پیش‌فرض `False` است. |
| resize | `bool` | **اختیاری** - تنظیم ارتفاع کیبورد متناسب با دکمه‌ها. مقدار پیش‌فرض `True` است. |
| input_field_placeholder | `str` | **اختیاری** - متن راهنمای داخل کادر ورودی. مقدار پیش‌فرض `""` است. |

---

## **ReplyKeyboardRemove**

برای مخفی یا حذف کردن کیبورد استاندارد فعال در چت کاربر استفاده می‌شود.

| پارامتر سازنده | نوع | توضیحات |
|---------------|-----|---------|
| *(ندارد)* | — | مقدار `remove_keyboard` به‌صورت پیش‌فرض `True` تنظیم می‌شود. |

---

## مثال استفاده

```python
#inline keypad

import asyncio
from soroushpy import Client
from soroushpy.keyboards import InlineKeypad, InlineRow, InlineButton
from soroushpy.models import Update
from soroushpy.conditions import equals, callback_query

app = Client("BOT_TOKEN")

keypad = InlineKeypad(
    [
        InlineRow(
            [
                InlineButton("Hello", callback_data="hello"),
                InlineButton("Website", url="https://www.google.com"),
            ]
        )
    ]
)


@app.on_update(equals("/start"))
async def start_handler(update: Update):
    await app.send_message(update.message.chat.id, "Choose:", reply_markup=keypad)


@app.on_update(callback_query("hello"))
async def hello_handler(update: Update):
    cb = update.callback_query
    await app.answer_callback_query(cb.id, text="Hi!")
    await app.edit_message_text(cb.message.chat.id, cb.message.message_id, "You clicked Hello")


asyncio.run(app.run())
```

```python
#reply keypad 

import asyncio
from soroushpy import Client
from soroushpy.keyboards import Keypad, KeypadRow, Button
from soroushpy.models import Update
from soroushpy.conditions import equals

app = Client("BOT_TOKEN")

keypad = Keypad(
    [
        KeypadRow(
            [
                Button("Hello"),
                Button("Help"),
            ]
        ),
        KeypadRow(
            [
                Button("Send my phone", request_contact=True),
            ]
        ),
    ],
    resize = True
)


@app.on_update(equals("/start"))
async def start_handler(update: Update):
    await app.send_message(update.message.chat.id, "Choose:", reply_markup=keypad)


@app.on_update(equals("Hello"))
async def hello_handler(update: Update):
    await app.send_message(update.message.chat.id, "Hi!")


@app.on_update(equals("Help"))
async def help_handler(update: Update):
    await app.send_message(update.message.chat.id, "This is a reply keyboard example.")


asyncio.run(app.run())
```
