from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup
)

from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

# =====================================
# CONFIG
# =====================================

TOKEN = "8424480427:AAH7eLFtXuwF4WGh_CapPdfoXVfpsH-9Mro"

WA_NUMBER = "6285813226412"

# =====================================
# PRODUK
# =====================================

products = {

    "ffh4x": {
        "name": "FFH4X",
        "price": "Rp3.000"
    },

    "v1": {
        "name": "VIP_V1",
        "price": "Rp5.000"
    },

    "v2": {
        "name": "VIP _V2",
        "price": "Rp5.000"
    },

    "v3": {
        "name": "VIP_V3",
        "price": "Rp7.000"
    },

    "vvip": {
        "name": "VVIP_V1",
        "price": "Rp10.000"
    }
}

# =====================================
# START
# =====================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = f"""
╔════════════════════════╗
       ⚡ ARKZZ STORE ⚡
╚════════════════════════╝

👋 Welcome {update.effective_user.first_name}

╭──────────────────╮
│ 🚀 Status : ONLINE
│ ⚡ Speed  : FAST RESPONSE
│ 💎 Store  : PREMIUM
│ 🔒 Secure Payment
╰──────────────────╯

📦 LIST PRODUCT:

• FFH4X  = Rp3K
• VIP V1  = Rp3K
• VIP V2  = Rp5K
• VIP V3   = Rp7K
• VVIP V1 = Rp10K

Pilih produk di bawah 👇
"""

    keyboard = [

        [
            InlineKeyboardButton(
                "💎 FFH4X - 3K",
                callback_data="ffh4x"
            )
        ],

        [
            InlineKeyboardButton(
                "💎 VIP V1 - 3K",
                callback_data="v1"
            )
        ],

        [
            InlineKeyboardButton(
                "🔥 VIP V2 - 5K",
                callback_data="v2"
            )
        ],

        [
            InlineKeyboardButton(
                "👑 VIP V3 - 7K",
                callback_data="v3"
            )
        ],

        [
            InlineKeyboardButton(
                "⚡ VVIP V1 - 10k",
                callback_data="vvip"
            )
        ],
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        text,
        reply_markup=reply_markup
    )

# =====================================
# BUTTON
# =====================================

async def tombol(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    product_id = query.data

    # =====================================
    # PILIH PRODUK
    # =====================================

    if product_id in products:

        product = products[product_id]

        text = f"""
╔════════════════╗
      📦 PRODUCT DETAIL
╚════════════════╝

📦 Produk : {product['name']}
💰 Harga  : {product['price']}

━━━━━━━━━━━━━━
Pilih pembayaran:
━━━━━━━━━━━━━━
"""

        keyboard = [

            [
                InlineKeyboardButton(
                    "📱 QRIS",
                    callback_data=f"qris_{product_id}"
                )
            ],

            [
                InlineKeyboardButton(
                    "🏦 TRANSFER",
                    callback_data=f"tf_{product_id}"
                )
            ]

        ]

        reply_markup = InlineKeyboardMarkup(keyboard)

        await query.message.reply_text(
            text,
            reply_markup=reply_markup
        )

    # =====================================
    # QRIS
    # =====================================

    elif query.data.startswith("qris_"):

        product_id = query.data.replace("qris_", "")

        product = products[product_id]

        caption = f"""
╔════════════════╗
       📱 QRIS PAYMENT
╚════════════════╝

📦 Produk : {product['name']}
💰 Harga  : {product['price']}

✅ Silakan scan QRIS di atas.

📸 Setelah pembayaran:
Kirim bukti transfer ke WhatsApp admin.

━━━━━━━━━━━━━━
WhatsApp Admin:
━━━━━━━━━━━━━━

https://wa.me/{WA_NUMBER}?text=Halo%20Admin%0A%0AProduk:%20{product['name']}%0AHarga:%20{product['price']}%0A%0ASaya%20sudah%20bayar%20via%20QRIS.
"""

        await query.message.reply_photo(
            photo=open("qris.jpg", "rb"),
            caption=caption
        )

    # =====================================
    # TRANSFER
    # =====================================

    elif query.data.startswith("tf_"):

        product_id = query.data.replace("tf_", "")

        product = products[product_id]

        text = f"""
╔════════════════╗
      🏦 TRANSFER PAYMENT
╚════════════════╝

📦 Produk : {product['name']}
💰 Harga  : {product['price']}

🏦 DANA : 085790488255

📸 Setelah transfer:
Kirim bukti pembayaran ke WhatsApp admin.

━━━━━━━━━━━━━━
WhatsApp Admin:
━━━━━━━━━━━━━━

https://wa.me/{WA_NUMBER}?text=Halo%20Admin%0A%0AProduk:%20{product['name']}%0AHarga:%20{product['price']}%0A%0ASaya%20sudah%20melakukan%20transfer%20dan%20ingin%20mengirim%20bukti%20pembayaran.
"""

        await query.message.reply_text(text)

# =====================================
# RUN BOT
# =====================================

app = (
    ApplicationBuilder()
    .token(TOKEN)
    .build()
)

app.add_handler(
    CommandHandler("start", start)
)

app.add_handler(
    CallbackQueryHandler(tombol)
)

print("⚡ ARKZZ STORE ONLINE...")

app.run_polling(
    poll_interval=1,
    timeout=100,
    bootstrap_retries=20
)