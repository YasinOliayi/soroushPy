# `soroushpy`

`soroushpy` یک کتابخانه‌ی کاملاً **Async** برای ساخت ربات‌های پیام‌رسان سروش‌پلاس با زبان Python است. این کتابخانه با هدف ساده‌تر کردن توسعه‌ی ربات‌ها و ارائه‌ی یک رابط ساده، مدرن و منعطف برای `Bot API` سروش‌پلاس طراحی شده است.

این کتابخانه با بهره‌گیری از قابلیت‌های `async` و `await`، امکان توسعه‌ی ربات‌های سریع، مقیاس‌پذیر و قابل نگهداری را فراهم می‌کند و تلاش می‌کند تجربه‌ای روان و لذت‌بخش برای توسعه‌دهندگان ایجاد کند.

- [GitHub](https://github.com/YasinOliayi/soroushpy)
- [PyPI](https://pypi.org/project/soroushpy/)

## ویژگی‌ها

- کاملاً مبتنی بر `async` و `await`
- پشتیبانی از `Long Polling` و `Webhook`
- پوشش کامل متدها و مدل‌های `Bot API` سروش‌پلاس
- فیلترهای انعطاف‌پذیر و قدرتمند برای مدیریت آپدیت‌ها
- Type Hint کامل و توسعه‌ی سریع با IDE
- منتشرشده تحت مجوز `MIT`

## نصب

برای نصب `soroushpy` دستور زیر را اجرا کنید:

```bash
pip install soroushpy
```

## شروع سریع

```python
from soroushpy import Client
from soroushpy.models import Update
from soroushpy.conditions import text

import asyncio

app = Client("BOT_TOKEN")


@app.on_update(text)
async def main(update : Update):

    await app.send_message(update.message.chat.id, 
                           update.message.text, 
                           reply_to_message_id = update.message.message_id)


asyncio.run(app.run())
```

---

پس از آشنایی با نحوه‌ی راه‌اندازی `soroushpy`، می‌توانید از طریق منوی مستندات به بخش‌های مختلف مانند **متدها**، **مدل‌ها** و سایر اجزای کتابخانه مراجعه کنید.