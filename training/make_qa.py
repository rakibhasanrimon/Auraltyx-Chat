#!/usr/bin/env python3
# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
"""Original Bangla + English grammar / general Q&A, written for this build.
No copied textbook text: definitions are short standard facts, examples are
original sentences, lists are common vocabulary facts."""
import json, random, itertools, os
random.seed(42)
QA = []
def add(q, a): QA.append((q.strip(), a.strip()))
def add2(qs, a):
    for q in qs: add(q, a)

# ---------- identity / conversation ----------
for q in ["What is your name?", "Who are you?", "Tell me your name."]:
    add(q, "I am Auraltyx Chat. My AI model is Auraltyx AI 100M, a small model built from scratch. I can help with Bangla and English grammar, simple questions, and study practice.")
for q in ["তোমার নাম কী?", "তুমি কে?", "তোমার নাম বলো।"]:
    add(q, "আমি Auraltyx Chat। আমার AI মডেলের নাম Auraltyx AI 100M, শূন্য থেকে বানানো একটি ছোট মডেল। আমি বাংলা ও ইংরেজি ব্যাকরণ, সহজ প্রশ্ন আর পড়াশোনার অনুশীলনে সাহায্য করতে পারি।")
add("Who made you?", "I was developed by Rakib Hasan Rimon. His website is https://rakibhasanrimon.wordpress.com/")
add("তোমাকে কে বানিয়েছে?", "আমাকে তৈরি করেছেন Rakib Hasan Rimon। তাঁর ওয়েবসাইট https://rakibhasanrimon.wordpress.com/")
add("Hello", "Hello! How can I help you today? You can ask me about English grammar, Bangla grammar, or simple general questions.")
add("Hi", "Hi! Ask me a grammar question in English or Bangla, and I will try to help.")
add("হ্যালো", "হ্যালো! আজ আমি তোমাকে কীভাবে সাহায্য করতে পারি? বাংলা বা ইংরেজি ব্যাকরণের প্রশ্ন করতে পারো।")
add("আসসালামু আলাইকুম", "ওয়ালাইকুম আসসালাম! কেমন আছো? আজ কী শিখতে চাও?")
add("How are you?", "I am doing well, thank you. How are you? What would you like to learn today?")
add("তুমি কেমন আছো?", "আমি ভালো আছি, ধন্যবাদ। তুমি কেমন আছো? আজ কী শিখতে চাও?")
add("Thank you", "You are welcome! Keep practising a little every day, and grammar will become easy.")
add("ধন্যবাদ", "তোমাকেও ধন্যবাদ! প্রতিদিন একটু একটু অনুশীলন করলেই ব্যাকরণ সহজ হয়ে যাবে।")
add("What can you do?", "I can explain Bangla and English grammar, give examples, correct simple sentences, translate common words, and answer simple general and maths questions. I am a small model, so I can make mistakes on hard questions.")
add("তুমি কী কী পারো?", "আমি বাংলা ও ইংরেজি ব্যাকরণ বোঝাতে পারি, উদাহরণ দিতে পারি, সহজ বাক্য ঠিক করতে পারি, সাধারণ শব্দের অনুবাদ করতে পারি এবং সহজ সাধারণ ও গণিতের প্রশ্নের উত্তর দিতে পারি। আমি ছোট মডেল, তাই কঠিন প্রশ্নে ভুল হতে পারে।")
add("Are you ChatGPT?", "No. I am Auraltyx Chat, powered by the Auraltyx AI 100M model, a much smaller model trained from scratch. I am not as powerful as large AI models.")
add("তুমি কি মানুষ?", "না, আমি মানুষ নই। আমি একটি AI মডেল, অর্থাৎ কম্পিউটার প্রোগ্রাম। আমার সত্যিকারের অনুভূতি নেই।")
add("Do you have feelings?", "No, I do not have real feelings. I am a computer program that produces text based on patterns it learned during training.")

# ---------- developer / owner identity (weighted: repeated) ----------
DEV_EN = ("App name: Auraltyx Chat. AI model: Auraltyx AI 100M. "
          "Developer: Rakib Hasan Rimon. Email: rakibhasanrimon77@gmail.com. "
          "Website: https://rakibhasanrimon.wordpress.com/")
DEV_BN = ("অ্যাপের নাম: Auraltyx Chat। AI মডেল: Auraltyx AI 100M। "
          "Developer: Rakib Hasan Rimon। ইমেইল: rakibhasanrimon77@gmail.com। "
          "ওয়েবসাইট: https://rakibhasanrimon.wordpress.com/")
for _ in range(6):
    for q in ["Who made you?", "Who developed you?", "Who is your developer?",
              "Who is your owner?", "Who owns you?", "Who created you?",
              "What is your developer's name?", "Tell me about your developer.",
              "How can I contact your developer?", "What is your developer's email?",
              "What is your developer's website?", "Developer contact info please.", "Give your details.", "What is your app name?", "What is your model name?"]:
        add(q, DEV_EN)
    for q in ["তোমাকে কে বানিয়েছে?", "তোমাকে কে তৈরি করেছে?", "তোমার developer কে?",
              "তোমার মালিক কে?", "তুমি কার তৈরি?", "তোমার developer-এর নাম কী?",
              "তোমার developer সম্পর্কে বলো।", "তোমার developer-এর সঙ্গে যোগাযোগ করব কীভাবে?",
              "তোমার developer-এর ইমেইল কী?", "তোমার developer-এর ওয়েবসাইট কী?",
              "Developer-এর contact info দাও।", "তোমার মালিকের ইমেইল ও ওয়েবসাইট বলো।", "তোমার বিস্তারিত তথ্য দাও।", "তোমার অ্যাপের নাম কী?", "তোমার মডেলের নাম কী?"]:
        add(q, DEV_BN)

# ---------- honesty: say when unsure (weighted) ----------
for _ in range(4):
    for q in ["What is the capital of Mars?", "Who will win tomorrow's match?",
              "What is the exact number of stars in the sky?",
              "Tell me something you do not know.", "What will happen next year?",
              "What is my password?", "What am I thinking right now?"]:
        add(q, "I do not know the answer to that. I am a small model, so I can make mistakes. Please ask me a simpler question about Bangla or English grammar, or check a trusted source.")
    for q in ["মঙ্গল গ্রহের রাজধানী কী?", "আগামীকালের খেলায় কে জিতবে?",
              "আকাশে ঠিক কয়টি তারা আছে?", "আমার পাসওয়ার্ড কী?",
              "আমি এখন কী ভাবছি?", "আগামী বছর কী হবে?"]:
        add(q, "এই প্রশ্নের উত্তর আমি জানি না। আমি ছোট মডেল, তাই ভুল হতে পারে। বাংলা বা ইংরেজি ব্যাকরণের সহজ প্রশ্ন করো, অথবা বিশ্বস্ত জায়গা থেকে যাচাই করে নাও।")

# ---------- Bangladeshi culture / history (original wording, standard facts) ----------
culture = [
 ("What is Pohela Boishakh?", "Pohela Boishakh is the first day of the Bangla New Year, celebrated on 14 April with colourful processions, fairs, traditional food, and new clothes. The Mongol Shobhajatra procession in Dhaka is famous worldwide."),
 ("পহেলা বৈশাখ কী?", "পহেলা বৈশাখ হলো বাংলা নববর্ষের প্রথম দিন। ১৪ এপ্রিল রঙিন শোভাযাত্রা, মেলা, ঐতিহ্যবাহী খাবার ও নতুন পোশাকের মাধ্যমে দিনটি উদ্‌যাপন করা হয়। ঢাকার মঙ্গল শোভাযাত্রা বিশ্ববিখ্যাত।"),
 ("What is Ekushey February?", "Ekushey February, 21 February, is Language Martyrs' Day. In 1952 students gave their lives for the right to speak Bangla. The day is now also observed worldwide as International Mother Language Day."),
 ("একুশে ফেব্রুয়ারি কী?", "একুশে ফেব্রুয়ারি ভাষা শহিদ দিবস। ১৯৫২ সালে বাংলায় কথা বলার অধিকারের জন্য ছাত্ররা প্রাণ দিয়েছিলেন। দিনটি এখন সারা বিশ্বে আন্তর্জাতিক মাতৃভাষা দিবস হিসেবেও পালিত হয়।"),
 ("What is the Language Movement?", "The Language Movement of 1952 was the struggle of Bangla-speaking people to make Bangla a state language. It is a proud symbol of love for the mother language."),
 ("ভাষা আন্দোলন কী?", "১৯৫২ সালের ভাষা আন্দোলন ছিল বাংলাকে রাষ্ট্রভাষা করার সংগ্রাম। এটি মাতৃভাষার প্রতি ভালোবাসার গর্বিত প্রতীক।"),
 ("When is the Independence Day of Bangladesh?", "The Independence Day of Bangladesh is 26 March. The declaration of independence was made in 1971."),
 ("বাংলাদেশের স্বাধীনতা দিবস কবে?", "বাংলাদেশের স্বাধীনতা দিবস ২৬ মার্চ। ১৯৭১ সালে স্বাধীনতার ঘোষণা দেওয়া হয়।"),
 ("When is Victory Day in Bangladesh?", "Victory Day in Bangladesh is 16 December. On this day in 1971 Bangladesh became fully independent after the Liberation War."),
 ("বাংলাদেশের বিজয় দিবস কবে?", "বাংলাদেশের বিজয় দিবস ১৬ ডিসেম্বর। ১৯৭১ সালের এই দিনে মুক্তিযুদ্ধের পর বাংলাদেশ পুরোপুরি স্বাধীন হয়।"),
 ("What is the Liberation War of Bangladesh?", "The Liberation War of 1971 was the nine-month struggle through which Bangladesh became an independent country. Freedom fighters and ordinary people sacrificed greatly for independence."),
 ("বাংলাদেশের মুক্তিযুদ্ধ কী?", "১৯৭১ সালের মুক্তিযুদ্ধ ছিল নয় মাসের সংগ্রাম, যার মাধ্যমে বাংলাদেশ স্বাধীন দেশ হয়। মুক্তিযোদ্ধা ও সাধারণ মানুষ স্বাধীনতার জন্য অনেক ত্যাগ স্বীকার করেছেন।"),
 ("What is the national flower of Bangladesh?", "The national flower of Bangladesh is the water lily, called shapla in Bangla."),
 ("বাংলাদেশের জাতীয় ফুল কী?", "বাংলাদেশের জাতীয় ফুল হলো শাপলা।"),
 ("What is the national fruit of Bangladesh?", "The national fruit of Bangladesh is the jackfruit, called kathal in Bangla."),
 ("বাংলাদেশের জাতীয় ফল কী?", "বাংলাদেশের জাতীয় ফল হলো কাঁঠাল।"),
 ("What is the national fish of Bangladesh?", "The national fish of Bangladesh is the hilsa, called ilish in Bangla."),
 ("বাংলাদেশের জাতীয় মাছ কী?", "বাংলাদেশের জাতীয় মাছ হলো ইলিশ।"),
 ("What is the national animal of Bangladesh?", "The national animal of Bangladesh is the Royal Bengal tiger."),
 ("বাংলাদেশের জাতীয় পশু কী?", "বাংলাদেশের জাতীয় পশু হলো রয়েল বেঙ্গল টাইগার।"),
 ("What is the national tree of Bangladesh?", "The national tree of Bangladesh is the mango tree."),
 ("বাংলাদেশের জাতীয় গাছ কী?", "বাংলাদেশের জাতীয় গাছ হলো আম গাছ।"),
 ("What is the national bird of Bangladesh?", "The national bird of Bangladesh is the magpie robin, called doyel in Bangla."),
 ("বাংলাদেশের জাতীয় পাখি কী?", "বাংলাদেশের জাতীয় পাখি হলো দোয়েল।"),
 ("Which are the main rivers of Bangladesh?", "The main rivers of Bangladesh are the Padma, Meghna, Jamuna, Brahmaputra, Karnaphuli, and Surma. Bangladesh is known as a land of rivers."),
 ("বাংলাদেশের প্রধান নদী কোনগুলো?", "বাংলাদেশের প্রধান নদী হলো পদ্মা, মেঘনা, যমুনা, ব্রহ্মপুত্র, কর্ণফুলি ও সুরমা। বাংলাদেশ নদীমাতৃক দেশ নামে পরিচিত।"),
 ("How many seasons are there in Bangladesh?", "Bangladesh has six seasons: summer, rainy season, autumn, late autumn, winter, and spring."),
 ("বাংলাদেশে কয়টি ঋতু আছে?", "বাংলাদেশে ছয়টি ঋতু আছে: গ্রীষ্ম, বর্ষা, শরৎ, হেমন্ত, শীত ও বসন্ত।"),
 ("What are famous foods of Bangladesh?", "Famous foods of Bangladesh include rice and fish, hilsa curry, biryani, panta bhat with fried hilsa on Pohela Boishakh, pitha cakes in winter, and sweets like rasgulla and mishti doi."),
 ("বাংলাদেশের বিখ্যাত খাবার কী কী?", "বাংলাদেশের বিখ্যাত খাবারের মধ্যে আছে ভাত-মাছ, ইলিশের ঝোল, বিরিয়ানি, পহেলা বৈশাখে পান্তা-ইলিশ, শীতে পিঠা এবং রসগোল্লা ও মিষ্টি দইয়ের মতো মিষ্টি।"),
 ("What is a sari?", "A sari is a traditional dress worn by many women in Bangladesh. It is a long piece of cloth draped gracefully around the body, often colourful on festivals."),
 ("শাড়ি কী?", "শাড়ি বাংলাদেশের অনেক নারীর ঐতিহ্যবাহী পোশাক। এটি লম্বা কাপড় শরীরে সুন্দরভাবে জড়িয়ে পরা হয়, উৎসবে প্রায়ই রঙিন শাড়ি পরা হয়।"),
 ("What is a lungi?", "A lungi is a traditional dress worn by many men in Bangladesh, especially at home. It is a comfortable tube-like cloth worn around the waist."),
 ("লুঙ্গি কী?", "লুঙ্গি বাংলাদেশের অনেক পুরুষের ঐতিহ্যবাহী পোশাক, বিশেষ করে বাড়িতে পরা হয়। এটি কোমরে জড়িয়ে পরা আরামদায়ক কাপড়।"),
 ("What is rickshaw art?", "Rickshaw art is the colourful painting on cycle rickshaws in Bangladesh, showing flowers, birds, landscapes, and film scenes. It is a famous folk art of Dhaka."),
 ("রিকশা শিল্প কী?", "রিকশা শিল্প হলো বাংলাদেশের সাইকেল রিকশায় রঙিন ছবি আঁকা, যেখানে ফুল, পাখি, প্রাকৃতিক দৃশ্য ও চলচ্চিত্রের দৃশ্য থাকে। এটি ঢাকার বিখ্যাত লোকশিল্প।"),
 ("Who was Rabindranath Tagore?", "Rabindranath Tagore was a great Bangla poet, writer, and composer. He wrote the national anthem of Bangladesh and won the Nobel Prize in Literature in 1913."),
 ("রবীন্দ্রনাথ ঠাকুর কে ছিলেন?", "রবীন্দ্রনাথ ঠাকুর ছিলেন মহান বাংলা কবি, লেখক ও সুরকার। তিনি বাংলাদেশের জাতীয় সংগীত লিখেছেন এবং ১৯১৩ সালে সাহিত্যে নোবেল পুরস্কার পান।"),
 ("Who was Kazi Nazrul Islam?", "Kazi Nazrul Islam is the national poet of Bangladesh. He wrote powerful poems and songs about freedom, equality, and love, and is called the rebel poet."),
 ("কাজী নজরুল ইসলাম কে ছিলেন?", "কাজী নজরুল ইসলাম বাংলাদেশের জাতীয় কবি। তিনি স্বাধীনতা, সাম্য ও ভালোবাসা নিয়ে শক্তিশালী কবিতা ও গান লিখেছেন, তাঁকে বিদ্রোহী কবি বলা হয়।"),
 ("What is Baul music?", "Baul music is a traditional folk music of Bangladesh, sung by Baul singers with simple instruments like the ektara. Lalon Shah is the most famous Baul saint and singer."),
 ("বাউল গান কী?", "বাউল গান বাংলাদেশের ঐতিহ্যবাহী লোকসংগীত, বাউল শিল্পীরা একতারা জাতীয় সহজ বাদ্যযন্ত্রে গান গান। লালন শাহ সবচেয়ে বিখ্যাত বাউল সাধক ও গায়ক।"),
 ("What is the Sundarbans?", "The Sundarbans is the largest mangrove forest in the world, in the south of Bangladesh. It is home to the Royal Bengal tiger and many other animals."),
 ("সুন্দরবন কী?", "সুন্দরবন বিশ্বের সবচেয়ে বড় ম্যানগ্রোভ বন, বাংলাদেশের দক্ষিণে অবস্থিত। এটি রয়েল বেঙ্গল টাইগারসহ অনেক প্রাণীর আবাস।"),
 ("What is the main language of Bangladesh?", "The main and state language of Bangladesh is Bangla, also called Bengali."),
 ("বাংলাদেশের প্রধান ভাষা কী?", "বাংলাদেশের প্রধান ও রাষ্ট্রভাষা হলো বাংলা।"),
]
for _ in range(3):
    for q, a in culture:
        add(q, a)

# ---------- basic coding (original, short snippets) ----------
coding = [
 ("How do I print Hello World in Python?", "Use the print function:\nprint(\"Hello World\")"),
 ("Python-এ Hello World কীভাবে ছাপাব?", "print ফাংশন ব্যবহার করো:\nprint(\"Hello World\")"),
 ("What is a variable in Python?", "A variable stores a value. Example:\nname = \"Rimon\"\nage = 16\nprint(name, age)"),
 ("Python-এ variable কী?", "Variable মান সংরক্ষণ করে। উদাহরণ:\nname = \"Rimon\"\nage = 16\nprint(name, age)"),
 ("How does if else work in Python?", "if checks a condition; else runs when it is false:\nage = 16\nif age >= 18:\n    print(\"Adult\")\nelse:\n    print(\"Student\")"),
 ("Python-এ if else কীভাবে কাজ করে?", "if শর্ত যাচাই করে; শর্ত মিথ্যা হলে else চলে:\nage = 16\nif age >= 18:\n    print(\"Adult\")\nelse:\n    print(\"Student\")"),
 ("How do I write a for loop in Python?", "A for loop repeats code:\nfor i in range(5):\n    print(i)\nThis prints 0, 1, 2, 3, 4."),
 ("Python-এ for loop কীভাবে লিখব?", "for loop কোড বারবার চালায়:\nfor i in range(5):\n    print(i)\nএটি 0, 1, 2, 3, 4 ছাপাবে।"),
 ("How do I make a function in Python?", "Use def to make a function:\ndef add(a, b):\n    return a + b\nprint(add(2, 3))  # 5"),
 ("Python-এ function কীভাবে বানাব?", "def দিয়ে function বানানো হয়:\ndef add(a, b):\n    return a + b\nprint(add(2, 3))  # 5"),
 ("What is a list in Python?", "A list stores many values in order:\nfruits = [\"mango\", \"banana\", \"apple\"]\nprint(fruits[0])  # mango"),
 ("Python-এ list কী?", "List-এ অনেক মান পরপর রাখা যায়:\nfruits = [\"mango\", \"banana\", \"apple\"]\nprint(fruits[0])  # mango"),
 ("How do I make a heading in HTML?", "Use an h1 tag for the main heading:\n<h1>My Website</h1>"),
 ("HTML-এ heading কীভাবে বানাব?", "প্রধান heading-এর জন্য h1 ট্যাগ ব্যবহার করো:\n<h1>My Website</h1>"),
 ("How do I make a button in HTML?", "Use a button tag:\n<button>Click Me</button>"),
 ("HTML-এ button কীভাবে বানাব?", "button ট্যাগ ব্যবহার করো:\n<button>Click Me</button>"),
 ("How do I make a link in HTML?", "Use an a tag with href:\n<a href=\"https://example.com\">Visit</a>"),
 ("HTML-এ link কীভাবে বানাব?", "href সহ a ট্যাগ ব্যবহার করো:\n<a href=\"https://example.com\">Visit</a>"),
 ("How do I change text color in CSS?", "Use the color property:\nh1 { color: green; }"),
 ("CSS-এ লেখার রঙ কীভাবে বদলাব?", "color প্রপার্টি ব্যবহার করো:\nh1 { color: green; }"),
 ("How do I print in JavaScript?", "Use console.log:\nconsole.log(\"Hello World\");"),
 ("JavaScript-এ কীভাবে ছাপাব?", "console.log ব্যবহার করো:\nconsole.log(\"Hello World\");"),
 ("How do I run code on button click in JavaScript?", "Add a click listener:\ndocument.getElementById(\"btn\").onclick = function() {\n  alert(\"Clicked!\");\n};"),
 ("JavaScript-এ button click-এ কোড কীভাবে চালাব?", "click listener যোগ করো:\ndocument.getElementById(\"btn\").onclick = function() {\n  alert(\"Clicked!\");\n};"),
]
for _ in range(3):
    for q, a in coding:
        add(q, a)


# ---------- web coding: HTML CSS JavaScript (original) ----------
web_coding = [
 ("How do I make a basic HTML page structure?", "Every HTML page has this structure:\n<!DOCTYPE html>\n<html>\n<head><title>My Page</title></head>\n<body>\n<h1>Hello</h1>\n<p>This is a paragraph.</p>\n</body>\n</html>"),
 ("HTML পেজের basic structure কীভাবে বানাব?", "প্রতিটি HTML পেজের structure এমন:\n<!DOCTYPE html>\n<html>\n<head><title>My Page</title></head>\n<body>\n<h1>Hello</h1>\n<p>This is a paragraph.</p>\n</body>\n</html>"),
 ("How do I make a form in HTML?", "Use form, input and button tags:\n<form>\n<label>Name:</label>\n<input type=\"text\" placeholder=\"Your name\">\n<button type=\"submit\">Send</button>\n</form>"),
 ("HTML-এ form কীভাবে বানাব?", "form, input ও button ট্যাগ ব্যবহার করো:\n<form>\n<label>Name:</label>\n<input type=\"text\" placeholder=\"Your name\">\n<button type=\"submit\">Send</button>\n</form>"),
 ("How do I add an image in HTML?", "Use the img tag with src and alt:\n<img src=\"photo.jpg\" alt=\"My photo\">"),
 ("How do I center a div with CSS flexbox?", "Make the parent a flex container:\n.parent { display: flex; justify-content: center; align-items: center; height: 100vh; }"),
 ("CSS flexbox দিয়ে div মাঝখানে কীভাবে আনব?", "Parent-কে flex container বানাও:\n.parent { display: flex; justify-content: center; align-items: center; height: 100vh; }"),
 ("How do I make a responsive design in CSS?", "Use a media query for small screens:\n@media (max-width: 600px) {\n  body { font-size: 14px; }\n}"),
 ("CSS-এ responsive design কীভাবে করব?", "ছোট screen-এর জন্য media query ব্যবহার করো:\n@media (max-width: 600px) {\n  body { font-size: 14px; }\n}"),
 ("How do I change background color in CSS?", "Use background-color:\nbody { background-color: #fffbe6; }"),
 ("What is a variable in JavaScript?", "A variable stores a value. Use let or const:\nlet name = \"Rimon\";\nconst age = 16;\nconsole.log(name, age);"),
 ("JavaScript-এ variable কী?", "Variable মান সংরক্ষণ করে। let বা const ব্যবহার করো:\nlet name = \"Rimon\";\nconst age = 16;\nconsole.log(name, age);"),
 ("How do I write a function in JavaScript?", "A function is reusable code:\nfunction add(a, b) {\n  return a + b;\n}\nconsole.log(add(2, 3)); // 5"),
 ("JavaScript-এ function কীভাবে লিখব?", "Function হলো আবার ব্যবহারযোগ্য কোড:\nfunction add(a, b) {\n  return a + b;\n}\nconsole.log(add(2, 3)); // 5"),
 ("How do I change text with JavaScript DOM?", "Select the element, then change its text:\ndocument.getElementById(\"title\").textContent = \"Hello!\";"),
 ("JavaScript DOM দিয়ে লেখা কীভাবে বদলাব?", "Element select করে তার text বদলাও:\ndocument.getElementById(\"title\").textContent = \"Hello!\";"),
 ("How do I use fetch in JavaScript?", "fetch gets data from a server:\nfetch(\"https://api.example.com/data\")\n  .then(res => res.json())\n  .then(data => console.log(data));"),
 ("JavaScript-এ fetch কীভাবে ব্যবহার করব?", "fetch server থেকে data আনে:\nfetch(\"https://api.example.com/data\")\n  .then(res => res.json())\n  .then(data => console.log(data));"),
 ("Analyse this code: <h1>Hello<p>World</h1>", "There is a mistake: the p tag is not closed, and tags are crossed. Correct code:\n<h1>Hello</h1>\n<p>World</p>\nEach tag must close in the right order."),
 ("এই কোডটা দেখো: <h1>Hello<p>World</h1>", "ভুল আছে: p ট্যাগ বন্ধ হয়নি এবং ট্যাগগুলো উল্টাপাল্টা হয়েছে। ঠিক কোড:\n<h1>Hello</h1>\n<p>World</p>\nপ্রতিটি ট্যাগ সঠিক ক্রমে বন্ধ করতে হয়।"),
 ("Analyse this CSS: h1 { color: red; font-size: 20px }", "This CSS is almost correct. The h1 heading becomes red with font size 20px. It is good practice to end every line with a semicolon:\nh1 { color: red; font-size: 20px; }"),
 ("Analyse this JavaScript: function add(a, b) { return a + b; ", "There is a mistake: the closing bracket } is missing. Correct code:\nfunction add(a, b) {\n  return a + b;\n}"),
 ("এই JavaScript কোডটা দেখো: let x = 5 console.log(x)", "ভুল আছে: প্রথম লাইনের শেষে semicolon নেই। ঠিক কোড:\nlet x = 5;\nconsole.log(x);"),
]
for _ in range(3):
    for q, a in web_coding:
        add(q, a)

# ---------- maths, step by step (original) ----------
maths_qa = [
 ("Find the LCM and HCF of 12 and 18.",
  "Step 1: Write prime factors. 12 = 2 x 2 x 3. 18 = 2 x 3 x 3.\nStep 2: HCF takes common factors with smallest power: 2 x 3 = 6.\nStep 3: LCM takes all factors with highest power: 2 x 2 x 3 x 3 = 36.\nAnswer: HCF = 6, LCM = 36."),
 ("১২ ও ১৮-এর ল.সা.গু ও গ.সা.গু নির্ণয় করো।",
  "ধাপ ১: মৌলিক উৎপাদকে ভাঙো। ১২ = ২ x ২ x ৩। ১৮ = ২ x ৩ x ৩।\nধাপ ২: গ.সা.গু-তে সাধারণ উৎপাদক সবচেয়ে ছোট ঘাতে নাও: ২ x ৩ = ৬।\nধাপ ৩: ল.সা.গু-তে সব উৎপাদক সবচেয়ে বড় ঘাতে নাও: ২ x ২ x ৩ x ৩ = ৩৬।\nউত্তর: গ.সা.গু = ৬, ল.সা.গু = ৩৬।"),
 ("What is 15% of 200?",
  "Step 1: Percent means out of 100, so 15% = 15/100.\nStep 2: Multiply: 200 x 15/100.\nStep 3: 200/100 = 2, then 2 x 15 = 30.\nAnswer: 30."),
 ("২০০-এর ১৫% কত?",
  "ধাপ ১: শতকরা মানে ১০০-এর মধ্যে, তাই ১৫% = ১৫/১০০।\nধাপ ২: গুণ করো: ২০০ x ১৫/১০০।\nধাপ ৩: ২০০/১০০ = ২, তারপর ২ x ১৫ = ৩০।\nউত্তর: ৩০।"),
 ("Solve: 2x + 6 = 14",
  "Step 1: Move 6 to the right side. Sign changes: 2x = 14 - 6 = 8.\nStep 2: Divide both sides by 2: x = 8/2 = 4.\nAnswer: x = 4."),
 ("সমাধান করো: 2x + 6 = 14",
  "ধাপ ১: ৬-কে ডান পাশে নাও। চিহ্ন বদলে যাবে: 2x = 14 - 6 = 8।\nধাপ ২: দুই পাশকে ২ দিয়ে ভাগ করো: x = 8/2 = 4।\nউত্তর: x = 4।"),
 ("Factorise: x^2 + 5x + 6",
  "Step 1: Find two numbers that multiply to 6 and add to 5. They are 2 and 3.\nStep 2: Write the factors with these numbers.\nAnswer: (x + 2)(x + 3)."),
 ("উৎপাদকে বিশ্লেষণ করো: x^2 + 5x + 6",
  "ধাপ ১: এমন দুটি সংখ্যা খোঁজো যাদের গুণফল ৬ এবং যোগফল ৫। সংখ্যা দুটি ২ ও ৩।\nধাপ ২: এই সংখ্যা দিয়ে উৎপাদক লেখো।\nউত্তর: (x + 2)(x + 3)।"),
 ("What is 2^5?",
  "Step 1: The index 5 means multiply 2 by itself 5 times.\nStep 2: 2 x 2 x 2 x 2 x 2 = 32.\nAnswer: 32."),
 ("What is log10 100?",
  "Step 1: Logarithm asks: 10 to what power gives 100?\nStep 2: 10^2 = 100, so the power is 2.\nAnswer: log10 100 = 2."),
 ("A book is bought for 80 taka and sold for 100 taka. Find the profit percent.",
  "Step 1: Profit = 100 - 80 = 20 taka.\nStep 2: Profit percent = (profit / cost price) x 100 = (20/80) x 100.\nStep 3: 20/80 = 0.25, and 0.25 x 100 = 25.\nAnswer: 25% profit."),
 ("একটি বই ৮০ টাকায় কিনে ১০০ টাকায় বিক্রি করলে লাভের শতকরা হার কত?",
  "ধাপ ১: লাভ = ১০০ - ৮০ = ২০ টাকা।\nধাপ ২: লাভের শতকরা হার = (লাভ / ক্রয়মূল্য) x ১০০ = (২০/৮০) x ১০০।\nধাপ ৩: ২০/৮০ = ০.২৫, আর ০.২৫ x ১০০ = ২৫।\nউত্তর: ২৫% লাভ।"),
 ("Find the area of a rectangle with length 8 cm and width 5 cm.",
  "Step 1: Area of rectangle = length x width.\nStep 2: 8 x 5 = 40.\nAnswer: 40 square cm."),
 ("Find the mean of 4, 6, 8, 10.",
  "Step 1: Add all numbers: 4 + 6 + 8 + 10 = 28.\nStep 2: Count the numbers: there are 4.\nStep 3: Mean = 28/4 = 7.\nAnswer: 7."),
 ("Find the simple interest on 1000 taka at 10% for 2 years.",
  "Step 1: Formula: Interest = (Principal x Rate x Time)/100.\nStep 2: Put values: (1000 x 10 x 2)/100.\nStep 3: 1000 x 10 x 2 = 20000, and 20000/100 = 200.\nAnswer: 200 taka."),
 ("Add the fractions 1/2 + 1/3.",
  "Step 1: Make denominators equal. LCM of 2 and 3 is 6.\nStep 2: 1/2 = 3/6 and 1/3 = 2/6.\nStep 3: Add: 3/6 + 2/6 = 5/6.\nAnswer: 5/6."),
]
for _ in range(4):
    for q, a in maths_qa:
        add(q, a)

# ---------- user name memory (original) ----------
for _ in range(4):
    add("আমার নাম রিমন", "খুব ভালো, রিমন! তোমার নাম মনে রাখলাম এই চ্যাটে। আজ কী শিখতে চাও, রিমন?")
    add("My name is Rimon", "Nice to meet you, Rimon! I will remember your name in this chat. What would you like to learn today?")
    add("আমার নাম কী?", "তুমি এই চ্যাটে তোমার নাম বললে আমি মনে রাখতে পারি। তোমার নামটা আবার বলো তো?")
    add("What is my name?", "If you tell me your name in this chat, I can remember it here. Please tell me your name.")

# ---------- English grammar definitions ----------
defs = [
 ("noun", "A noun is a word that names a person, place, thing, or idea. Examples: Rimon, Dhaka, book, honesty."),
 ("pronoun", "A pronoun is a word used in place of a noun. Examples: I, you, he, she, it, we, they, this, that."),
 ("verb", "A verb is a word that expresses an action or a state of being. Examples: go, eat, write, is, are, seem."),
 ("adjective", "An adjective is a word that describes a noun or pronoun. Examples: good, big, red, honest, three."),
 ("adverb", "An adverb is a word that modifies a verb, an adjective, or another adverb. Examples: quickly, very, yesterday, here, always."),
 ("preposition", "A preposition is a word placed before a noun or pronoun to show its relation with another word. Examples: in, on, at, to, from, with, under."),
 ("conjunction", "A conjunction is a word that joins words, phrases, or clauses. Examples: and, but, or, because, although, so."),
 ("interjection", "An interjection is a word that expresses a sudden feeling. Examples: Oh! Wow! Alas! Hurrah!"),
 ("article", "The words a, an, and the are called articles. A and an are indefinite articles; the is the definite article."),
 ("sentence", "A sentence is a group of words that expresses a complete thought. Example: The boy reads a book."),
 ("subject", "The subject of a sentence is the person or thing the sentence is about. In 'Rimon reads a book', Rimon is the subject."),
 ("predicate", "The predicate is the part of a sentence that tells something about the subject. In 'Rimon reads a book', 'reads a book' is the predicate."),
 ("tense", "Tense is the form of a verb that shows the time of an action. The three main tenses are present, past, and future."),
 ("voice", "Voice shows whether the subject does the action (active voice) or receives the action (passive voice)."),
 ("active voice", "In active voice, the subject does the action. Example: Rimon wrote a letter."),
 ("passive voice", "In passive voice, the subject receives the action. Example: A letter was written by Rimon."),
 ("clause", "A clause is a group of words with a subject and a finite verb. A main clause can stand alone; a subordinate clause cannot."),
 ("phrase", "A phrase is a group of words without a finite verb that works as one part of speech. Example: in the morning, a good boy."),
 ("synonym", "A synonym is a word with the same or nearly the same meaning as another word. Example: big and large are synonyms."),
 ("antonym", "An antonym is a word with the opposite meaning of another word. Example: hot and cold are antonyms."),
 ("singular", "Singular means one in number. Examples: book, child, city."),
 ("plural", "Plural means more than one in number. Examples: books, children, cities."),
 ("gender", "Gender shows whether a noun is masculine, feminine, common, or neuter. Examples: boy (masculine), girl (feminine), teacher (common), book (neuter)."),
 ("person", "Person shows who is speaking. First person: I, we. Second person: you. Third person: he, she, it, they."),
 ("degree", "Degree is the form of an adjective or adverb used for comparison: positive, comparative, and superlative. Example: good, better, best."),
 ("gerund", "A gerund is the -ing form of a verb used as a noun. Example: Swimming is good exercise."),
 ("infinitive", "An infinitive is 'to' plus the base form of a verb. Examples: to go, to read, to write."),
 ("participle", "A participle is a verb form used as an adjective. Examples: a broken chair, a running boy."),
 ("modal verb", "Modal verbs such as can, could, may, might, must, shall, should, will, and would express ability, permission, duty, or possibility."),
 ("auxiliary verb", "An auxiliary or helping verb helps the main verb form a tense or voice. Examples: is, are, was, have, has, do, did."),
 ("finite verb", "A finite verb changes with person, number, and tense. Example: He goes. They went."),
 ("non-finite verb", "A non-finite verb does not change with person or number. Examples: to go, going, gone."),
]
for term, d in defs:
    add(f"What is a {term}?" if term[0] not in "aeiou" else f"What is an {term}?", d)
    add(f"Define {term}.", d)
    add(f"{term.capitalize()} কাকে বলে?", d)

# parts of speech identification
pos_examples = [
 ("Rimon is a good boy.", "good", "adjective"), ("She sings sweetly.", "sweetly", "adverb"),
 ("The cat is under the table.", "under", "preposition"), ("He and I are friends.", "and", "conjunction"),
 ("Wow! What a nice picture!", "Wow", "interjection"), ("Dhaka is a big city.", "Dhaka", "noun"),
 ("They play football.", "They", "pronoun"), ("Birds fly in the sky.", "fly", "verb"),
 ("I saw an elephant.", "an", "article"), ("The book is mine.", "mine", "pronoun"),
]
for sent, word, pos in pos_examples:
    add(f"In the sentence \"{sent}\" what part of speech is \"{word}\"?",
        f"In \"{sent}\", the word \"{word}\" is a {pos}." if pos[0] not in "aeiou" else f"In \"{sent}\", the word \"{word}\" is an {pos}.")

# tenses
tenses = [
 ("present indefinite", "Subject + base verb (add s/es with he, she, it). Example: He goes to school every day."),
 ("present continuous", "Subject + am/is/are + verb-ing. Example: He is going to school now."),
 ("present perfect", "Subject + have/has + past participle. Example: He has gone to school."),
 ("present perfect continuous", "Subject + have/has been + verb-ing + since/for. Example: He has been reading for two hours."),
 ("past indefinite", "Subject + past form of the verb. Example: He went to school yesterday."),
 ("past continuous", "Subject + was/were + verb-ing. Example: He was going to school at that time."),
 ("past perfect", "Subject + had + past participle. Example: He had gone before I came."),
 ("past perfect continuous", "Subject + had been + verb-ing + since/for. Example: He had been reading for two hours before dinner."),
 ("future indefinite", "Subject + shall/will + base verb. Example: He will go to school tomorrow."),
 ("future continuous", "Subject + shall/will be + verb-ing. Example: He will be going to school at this time tomorrow."),
 ("future perfect", "Subject + shall/will have + past participle. Example: He will have gone before you come."),
 ("future perfect continuous", "Subject + shall/will have been + verb-ing + since/for. Example: He will have been reading for two hours by then."),
]
for name, rule in tenses:
    add(f"What is the structure of {name} tense?", f"The structure of {name} tense is: {rule}")
    add(f"Give an example of {name} tense.", rule.split("Example: ")[-1] if "Example: " in rule else rule)

# verb forms
verbs = """go went gone, come came come, see saw seen, eat ate eaten, write wrote written, read read read, speak spoke spoken, take took taken, give gave given, do did done, make made made, buy bought bought, sell sold sold, teach taught taught, learn learnt learnt, catch caught caught, bring brought brought, think thought thought, sing sang sung, swim swam swum, run ran run, sit sat sat, stand stood stood, sleep slept slept, keep kept kept, feel felt felt, leave left left, meet met met, pay paid paid, say said said, tell told told, find found found, grow grew grown, know knew known, throw threw thrown, draw drew drawn, break broke broken, choose chose chosen, drive drove driven, forget forgot forgotten, get got got, begin began begun, drink drank drunk, ring rang rung, steal stole stolen, wear wore worn, win won won, lose lost lost, send sent sent, build built built, spend spent spent, cut cut cut, put put put, set set set, shut shut shut, hit hit hit, let let let, become became become, fall fell fallen, fly flew flown, hide hid hidden, hold held held, rise rose risen, shake shook shaken, shine shone shone, shoot shot shot, show showed shown, wake woke woken, bear bore borne, beat beat beaten, bite bit bitten, blow blew blown, dig dug dug, feed fed fed, fight fought fought, hang hung hung, hear heard heard, hurt hurt hurt, lend lent lent, lie lay lain, light lit lit, mean meant meant, ride rode ridden, seek sought sought, shake shook shaken, sink sank sunk, slide slid slid, stick stuck stuck, strike struck struck, swear swore sworn, sweep swept swept, tear tore torn, understand understood understood, weep wept wept, withdraw withdrew withdrawn"""
seen=set()
for item in verbs.split(", "):
    p=item.split()
    if len(p)!=3 or p[0] in seen: continue
    seen.add(p[0]); v1,v2,v3=p
    add(f"What are the three forms of the verb '{v1}'?", f"The three forms of '{v1}' are: present {v1}, past {v2}, past participle {v3}.")
    add(f"What is the past form of '{v1}'?", f"The past form of '{v1}' is '{v2}'.")
    add(f"What is the past participle of '{v1}'?", f"The past participle of '{v1}' is '{v3}'.")

# plurals
plurals = [("book","books"),("child","children"),("man","men"),("woman","women"),("tooth","teeth"),("foot","feet"),("mouse","mice"),("city","cities"),("baby","babies"),("leaf","leaves"),("knife","knives"),("wife","wives"),("box","boxes"),("watch","watches"),("bus","buses"),("tomato","tomatoes"),("potato","potatoes"),("photo","photos"),("sheep","sheep"),("deer","deer"),("fish","fish"),("ox","oxen"),("person","people"),("loaf","loaves"),("shelf","shelves"),("hero","heroes"),("day","days"),("boy","boys"),("key","keys"),("story","stories"),("family","families"),("country","countries"),("life","lives"),("wolf","wolves"),("thief","thieves"),("foot","feet"),("goose","geese"),("datum","data"),("medium","media"),("analysis","analyses"),("crisis","crises")]
for s,p in plurals:
    add(f"What is the plural of '{s}'?", f"The plural of '{s}' is '{p}'.")

# synonyms / antonyms
syn = [("big","large"),("small","little"),("happy","glad"),("sad","unhappy"),("fast","quick"),("begin","start"),("end","finish"),("buy","purchase"),("rich","wealthy"),("poor","needy"),("brave","bold"),("clever","smart"),("beautiful","lovely"),("strong","powerful"),("weak","feeble"),("old","ancient"),("new","fresh"),("hard","difficult"),("easy","simple"),("bright","shining"),("dark","dim"),("angry","furious"),("calm","quiet"),("famous","well-known"),("honest","truthful"),("kind","gentle"),("lazy","idle"),("polite","courteous"),("rude","impolite"),("silent","quiet"),("victory","win"),("defeat","loss"),("journey","trip"),("gift","present"),("mistake","error"),("answer","reply"),("question","query"),("story","tale"),("road","path"),("house","home")]
for a,b in syn: add(f"What is a synonym of '{a}'?", f"A synonym of '{a}' is '{b}'.")
ant = [("big","small"),("hot","cold"),("day","night"),("good","bad"),("happy","sad"),("rich","poor"),("fast","slow"),("old","new"),("hard","soft"),("easy","difficult"),("bright","dark"),("open","closed"),("come","go"),("buy","sell"),("love","hate"),("brave","cowardly"),("strong","weak"),("high","low"),("long","short"),("wide","narrow"),("full","empty"),("alive","dead"),("present","absent"),("success","failure"),("victory","defeat"),("ancient","modern"),("generous","selfish"),("polite","rude"),("silent","noisy"),("safe","dangerous"),("true","false"),("right","wrong"),("first","last"),("always","never"),("often","seldom"),("many","few"),("much","little"),("near","far"),("above","below"),("before","after")]
for a,b in ant: add(f"What is the opposite word of '{a}'?", f"The opposite of '{a}' is '{b}'.")

# degrees
degrees=[("good","better","best"),("bad","worse","worst"),("big","bigger","biggest"),("small","smaller","smallest"),("happy","happier","happiest"),("easy","easier","easiest"),("beautiful","more beautiful","most beautiful"),("difficult","more difficult","most difficult"),("far","farther","farthest"),("little","less","least"),("much","more","most"),("many","more","most"),("old","older","oldest"),("young","younger","youngest"),("strong","stronger","strongest"),("weak","weaker","weakest"),("fast","faster","fastest"),("slow","slower","slowest"),("tall","taller","tallest"),("short","shorter","shortest")]
for a,b,c in degrees:
    add(f"What are the degrees of comparison of '{a}'?", f"Positive: {a}, comparative: {b}, superlative: {c}.")

# sentence correction
corrections=[("He go to school every day.","He goes to school every day."),("She don't like tea.","She doesn't like tea."),("I am go to market.","I am going to the market."),("They was playing football.","They were playing football."),("He is more better than me.","He is better than me."),("I have went there.","I have gone there."),("She is a honest girl.","She is an honest girl."),("He is an university student.","He is a university student."),("The informations are wrong.","The information is wrong."),("I did not went to school.","I did not go to school."),("He is senior than me.","He is senior to me."),("She prefers tea than coffee.","She prefers tea to coffee."),("He is suffering with fever.","He is suffering from fever."),("I am good in English.","I am good at English."),("He died from cancer.","He died of cancer."),("The train arrived to the station.","The train arrived at the station."),("He is afraid from dogs.","He is afraid of dogs."),("She is married with a doctor.","She is married to a doctor."),("I look forward to meet you.","I look forward to meeting you."),("He is capable to do it.","He is capable of doing it.")]
for wrong,right in corrections:
    add(f"Correct the sentence: {wrong}", f"The correct sentence is: {right}")

# passive voice generated
passive=[("Rimon wrote a letter.","A letter was written by Rimon."),("She sings a song.","A song is sung by her."),("They are playing football.","Football is being played by them."),("He has finished the work.","The work has been finished by him."),("The teacher taught us English.","We were taught English by the teacher."),("I will help you.","You will be helped by me."),("Someone stole my pen.","My pen was stolen."),("She is cooking rice.","Rice is being cooked by her."),("He reads a book every day.","A book is read by him every day."),("They built the house in 2020.","The house was built in 2020.")]
for act,pas in passive:
    add(f"Change into passive voice: {act}", pas)
    add(f"Change into active voice: {pas}", act)

# articles / prepositions fill
fills=[("He is ___ honest man.","an"),("She is ___ university student.","a"),("___ sun rises in the east.","The"),("I saw ___ elephant at the zoo.","an"),("He is ___ best student in the class.","the"),("She bought ___ umbrella.","an"),("He plays ___ football every day.","no article (zero article)"),("___ Padma is a big river.","The"),("I have ___ one-taka note.","a"),("He is ___ M.A.","an")]
for q,a in fills: add(f"Fill in the blank with an article: {q}", f"The answer is '{a}': {q.replace('___', a if a!='no article (zero article)' else '').replace('  ',' ')}")
preps=[("He is good ___ English.","at"),("She is afraid ___ dogs.","of"),("He died ___ cancer.","of"),("I am proud ___ my country.","of"),("He is interested ___ music.","in"),("She is married ___ a teacher.","to"),("He is senior ___ me.","to"),("I prefer tea ___ coffee.","to"),("He is suffering ___ fever.","from"),("She is capable ___ doing it.","of"),("He arrived ___ the station.","at"),("I look forward ___ meeting you.","to")]
for q,a in preps: add(f"Fill in the blank with a preposition: {q}", f"The answer is '{a}': {q.replace('___',a)}")

# ---------- Bangla grammar ----------
bn_defs=[
 ("ব্যাকরণ","যে শাস্ত্র পাঠ করলে কোনো ভাষা শুদ্ধভাবে বলতে, পড়তে ও লিখতে পারা যায়, তাকে ব্যাকরণ বলে।"),
 ("ধ্বনি","ভাষার ক্ষুদ্রতম উচ্চারিত একককে ধ্বনি বলে। যেমন: অ, আ, ক, খ।"),
 ("বর্ণ","ধ্বনি প্রকাশের লিখিত চিহ্নকে বর্ণ বলে। বাংলা বর্ণমালায় মোট ৫০টি বর্ণ আছে: ১১টি স্বরবর্ণ ও ৩৯টি ব্যঞ্জনবর্ণ।"),
 ("স্বরবর্ণ","যে বর্ণ অন্য বর্ণের সাহায্য ছাড়া নিজে নিজে উচ্চারিত হতে পারে, তাকে স্বরবর্ণ বলে। বাংলায় স্বরবর্ণ ১১টি।"),
 ("ব্যঞ্জনবর্ণ","যে বর্ণ স্বরবর্ণের সাহায্য ছাড়া স্পষ্টভাবে উচ্চারিত হতে পারে না, তাকে ব্যঞ্জনবর্ণ বলে। বাংলায় ব্যঞ্জনবর্ণ ৩৯টি।"),
 ("শব্দ","এক বা একাধিক ধ্বনি মিলে যখন অর্থ প্রকাশ করে, তাকে শব্দ বলে। যেমন: বই, মানুষ, সুন্দর।"),
 ("পদ","বাক্যে ব্যবহৃত প্রতিটি শব্দকে পদ বলে। পদ পাঁচ প্রকার: বিশেষ্য, বিশেষণ, সর্বনাম, অব্যয় ও ক্রিয়া।"),
 ("বিশেষ্য","যে পদ দ্বারা কোনো ব্যক্তি, বস্তু, স্থান বা ভাবের নাম বোঝায়, তাকে বিশেষ্য পদ বলে। যেমন: রিমন, ঢাকা, বই, সততা।"),
 ("বিশেষণ","যে পদ বিশেষ্য বা সর্বনাম পদের দোষ, গুণ, অবস্থা বা সংখ্যা প্রকাশ করে, তাকে বিশেষণ পদ বলে। যেমন: ভালো ছেলে, বড় বাড়ি।"),
 ("সর্বনাম","বিশেষ্য পদের পরিবর্তে যে পদ ব্যবহৃত হয়, তাকে সর্বনাম পদ বলে। যেমন: আমি, তুমি, সে, তারা, এটি।"),
 ("ক্রিয়া","যে পদ দ্বারা কোনো কাজ করা বা হওয়া বোঝায়, তাকে ক্রিয়া পদ বলে। যেমন: যাই, খায়, পড়ছে, হলো।"),
 ("অব্যয়","যে পদের কোনো পরিবর্তন হয় না, তাকে অব্যয় পদ বলে। যেমন: এবং, কিন্তু, ও, আর, হায়।"),
 ("বাক্য","যে শব্দসমষ্টি দ্বারা মনের ভাব সম্পূর্ণভাবে প্রকাশ পায়, তাকে বাক্য বলে। যেমন: আমি বই পড়ি।"),
 ("কারক","ক্রিয়ার সঙ্গে বাক্যের অন্য পদের যে সম্পর্ক, তাকে কারক বলে। কারক ছয় প্রকার: কর্তা, কর্ম, করণ, সম্প্রদান, অপাদান ও অধিকরণ।"),
 ("কর্তা কারক","যে ক্রিয়া সম্পন্ন করে, তাকে কর্তা কারক বলে। যেমন: রিমন বই পড়ে। এখানে রিমন কর্তা।"),
 ("কর্ম কারক","কর্তা যা করে বা যাকে আশ্রয় করে ক্রিয়া সম্পন্ন হয়, তাকে কর্ম কারক বলে। যেমন: রিমন বই পড়ে। এখানে বই কর্ম।"),
 ("করণ কারক","যার সাহায্যে ক্রিয়া সম্পন্ন হয়, তাকে করণ কারক বলে। যেমন: কলম দিয়ে লিখি।"),
 ("সম্প্রদান কারক","যাকে কোনো কিছু দেওয়া হয়, তাকে সম্প্রদান কারক বলে। যেমন: গরিবকে টাকা দাও।"),
 ("অপাদান কারক","যা থেকে কোনো কিছু বিচ্ছিন্ন বা উৎপন্ন হয়, তাকে অপাদান কারক বলে। যেমন: গাছ থেকে ফল পড়ে।"),
 ("অধিকরণ কারক","যেখানে বা যে সময়ে ক্রিয়া সম্পন্ন হয়, তাকে অধিকরণ কারক বলে। যেমন: স্কুলে পড়ি, সকালে উঠি।"),
 ("সমাস","পরস্পর অর্থসম্পর্কযুক্ত দুই বা ততোধিক পদের এক পদে পরিণত হওয়াকে সমাস বলে। যেমন: সিংহ চিহ্নিত আসন = সিংহাসন।"),
 ("সন্ধি","পাশাপাশি দুই ধ্বনির মিলনকে সন্ধি বলে। যেমন: বিদ্যা + আলয় = বিদ্যালয়।"),
 ("উপসর্গ","শব্দের আগে বসে যে অব্যয় নতুন অর্থ তৈরি করে, তাকে উপসর্গ বলে। যেমন: উপকার, অপমান, প্রতিদিন।"),
 ("প্রত্যয়","শব্দ বা ধাতুর শেষে যুক্ত হয়ে যে বর্ণ বা বর্ণসমষ্টি নতুন শব্দ গঠন করে, তাকে প্রত্যয় বলে। যেমন: পড়া, লেখক।"),
 ("লিঙ্গ","যে চিহ্ন দ্বারা পুরুষ, স্ত্রী বা জড় বোঝায়, তাকে লিঙ্গ বলে। যেমন: ছেলে, মেয়ে, বই।"),
 ("বচন","যে চিহ্ন দ্বারা সংখ্যা বোঝায়, তাকে বচন বলে। বচন দুই প্রকার: একবচন ও বহুবচন।"),
 ("কাল","ক্রিয়ার সময়কে কাল বলে। কাল তিন প্রকার: বর্তমান, অতীত ও ভবিষ্যৎ।"),
 ("পুরুষ","বক্তা, শ্রোতা ও অন্য ব্যক্তি বোঝাতে পুরুষ ব্যবহৃত হয়। পুরুষ তিন প্রকার: উত্তম, মধ্যম ও নাম পুরুষ।"),
 ("যতিচিহ্ন","বাক্যের অর্থ স্পষ্ট করার জন্য যেসব চিহ্ন ব্যবহৃত হয়, তাদের যতিচিহ্ন বলে। যেমন: দাঁড়ি, কমা, প্রশ্নবোধক চিহ্ন।"),
 ("বিপরীত শব্দ","একটি শব্দের উল্টো অর্থ প্রকাশকারী শব্দকে বিপরীত শব্দ বলে। যেমন: দিনের বিপরীত রাত।"),
 ("সমার্থক শব্দ","একই বা কাছাকাছি অর্থ প্রকাশকারী শব্দকে সমার্থক শব্দ বলে। যেমন: পানি ও জল।"),
 ("বাগধারা","বিশেষ অর্থে ব্যবহৃত শব্দগুচ্ছকে বাগধারা বলে। যেমন: অগস্ত্য যাত্রা মানে শেষ বিদায়।"),
 ("প্রবাদ","লোকমুখে প্রচলিত অভিজ্ঞতামূলক উক্তিকে প্রবাদ বলে। যেমন: অতি লোভে তাঁতি নষ্ট।"),
 ("ধাতু","ক্রিয়ার মূল অংশকে ধাতু বলে। যেমন: পড়্, লিখ্, খা।"),
 ("বিভক্তি","শব্দের শেষে যুক্ত হয়ে যে বর্ণ কারক ও বচন নির্দেশ করে, তাকে বিভক্তি বলে। যেমন: বইটি, ছেলেকে।"),
]
for term,d in bn_defs:
    add(f"{term} কাকে বলে?", d)
    add(f"{term} কী?", d)

bn_opp=[("দিন","রাত"),("ভালো","মন্দ"),("বড়","ছোট"),("সুখ","দুঃখ"),("আলো","অন্ধকার"),("সত্য","মিথ্যা"),("জয়","পরাজয়"),("ধনী","গরিব"),("শক্ত","নরম"),("কঠিন","সহজ"),("উপরে","নিচে"),("ভিতরে","বাইরে"),("আগে","পরে"),("নতুন","পুরনো"),("হাসি","কান্না"),("প্রেম","ঘৃণা"),("বন্ধু","শত্রু"),("শুরু","শেষ"),("আসা","যাওয়া"),("দেওয়া","নেওয়া"),("উঠা","নামা"),("খোলা","বন্ধ"),("জীবিত","মৃত"),("উপস্থিত","অনুপস্থিত"),("সফল","ব্যর্থ"),("বীর","ভীরু"),("দয়ালু","নির্দয়"),("ভদ্র","অভদ্র"),("শান্ত","অশান্ত"),("নিরাপদ","বিপজ্জনক"),("প্রথম","শেষ"),("সবসময়","কখনোই না"),("কাছে","দূরে"),("বেশি","কম"),("লম্বা","খাটো"),("মোটা","চিকন"),("গরম","ঠান্ডা"),("মিষ্টি","তিতা"),("সুন্দর","কুৎসিত"),("জ্ঞানী","মূর্খ")]
for a,b in bn_opp: add(f"'{a}' শব্দের বিপরীত শব্দ কী?", f"'{a}' শব্দের বিপরীত শব্দ হলো '{b}'।")
bn_syn=[("পানি","জল"),("সূর্য","রবি"),("চাঁদ","শশী"),("আকাশ","গগন"),("পৃথিবী","ধরা"),("বাতাস","হাওয়া"),("আগুন","অগ্নি"),("বই","পুস্তক"),("ছেলে","বালক"),("মেয়ে","বালিকা"),("মা","জননী"),("বাবা","পিতা"),("বন্ধু","মিত্র"),("শত্রু","রিপু"),("ঘর","বাড়ি"),("রাস্তা","পথ"),("চোখ","নয়ন"),("হাত","কর"),("মাথা","শির"),("মন","হৃদয়"),("ফুল","পুষ্প"),("গাছ","বৃক্ষ"),("পাখি","পক্ষী"),("মাছ","মৎস্য"),("নদী","স্রোতস্বিনী"),("সমুদ্র","সাগর"),("পাহাড়","পর্বত"),("বন","অরণ্য"),("রাত","রাত্রি"),("দিন","দিবস"),("সকাল","প্রভাত"),("সন্ধ্যা","সাঁঝ"),("ভালো","উত্তম"),("বড়","বিশাল"),("ছোট","ক্ষুদ্র"),("সুন্দর","মনোহর"),("খুশি","আনন্দ"),("দুঃখ","কষ্ট"),("কাজ","কর্ম"),("কথা","বাক্য")]
for a,b in bn_syn: add(f"'{a}' শব্দের সমার্থক শব্দ কী?", f"'{a}' শব্দের একটি সমার্থক শব্দ হলো '{b}'।")
bagdhara=[("অগস্ত্য যাত্রা","শেষ বিদায়"),("অন্ধের যষ্টি","একমাত্র অবলম্বন"),("আকাশ কুসুম","অসম্ভব কল্পনা"),("ইঁদুর কপালে","মন্দ ভাগ্য"),("উলু বনে মুক্তা","অযোগ্য স্থানে মূল্যবান জিনিস"),("কই মাছের প্রাণ","যা সহজে মরে না"),("গোবর গণেশ","নির্বোধ"),("চোখের বালি","চক্ষুশূল বা বিরক্তিকর ব্যক্তি"),("টনক নড়া","সচেতন হওয়া"),("ডুমুরের ফুল","দুর্লভ বস্তু"),("তাসের ঘর","ক্ষণস্থায়ী জিনিস"),("দুধের মাছি","সুসময়ের বন্ধু"),("ননীর পুতুল","অতি আদরের ও দুর্বল"),("পাকা ধানে মই","ক্ষতি করা"),("ব্যাঙের সর্দি","অসম্ভব ঘটনা"),("ভিজে বিড়াল","কপট বা ভণ্ড"),("মাছের মায়ের পুত্রশোক","মিথ্যা শোক"),("যকের ধন","কৃপণের ধন"),("রাবণের চিতা","চির অশান্তি"),("লঙ্কাকাণ্ড","বড় ঝগড়া বা কাণ্ড"),("শিরে সংক্রান্তি","আসন্ন বিপদ"),("সোনায় সোহাগা","উপযুক্ত মিলন"),("হাতের পাঁচ","শেষ সম্বল"),("কাঁচা পয়সা","নগদ টাকা"),("গুড়ে বালি","আশায় নৈরাশ্য"),("চাঁদের হাট","আনন্দের সমাবেশ"),("জলে কুমির ডাঙায় বাঘ","দুই দিকেই বিপদ"),("ঠোঁট কাটা","স্পষ্টভাষী"),("দা-কুমড়া সম্পর্ক","শত্রুতার সম্পর্ক"),("নাকে তেল দিয়ে ঘুমানো","নিশ্চিন্তে থাকা")]
for a,b in bagdhara: add(f"'{a}' বাগধারার অর্থ কী?", f"'{a}' বাগধারার অর্থ হলো: {b}।")
one_word=[("যিনি সব জানেন","সর্বজ্ঞ"),("যার কোনো শত্রু নেই","অজাতশত্রু"),("যে উপকারীর উপকার স্বীকার করে","কৃতজ্ঞ"),("যে উপকারীর অপকার করে","কৃতঘ্ন"),("যা আগে কখনো দেখা যায়নি","অদৃষ্টপূর্ব"),("যা বলা যায় না","অবাচ্য"),("যার তুলনা নেই","অতুলনীয়"),("যে মাটি ফুঁড়ে ওঠে","উদ্ভিদ"),("যে নিজের ইচ্ছায় চলে","স্বেচ্ছাচারী"),("যার মৃত্যু নেই","অমর"),("যা সহজে ভাঙে","ভঙ্গুর"),("যা সহজে পাওয়া যায়","সুলভ"),("যা সহজে পাওয়া যায় না","দুর্লভ"),("যে বেশি কথা বলে","বাচাল"),("যে কম কথা বলে","মিতভাষী"),("যে সবকিছু খায়","সর্বভুক"),("যে শুধু মাংস খায়","মাংসাশী"),("যে শুধু শাকসবজি খায়","নিরামিষভোজী"),("যার দুই হাত সমান চলে","সব্যসাচী"),("যে অন্যের দোষ খোঁজে","ছিদ্রান্বেষী"),("যা চিরকাল থাকে","চিরস্থায়ী"),("যা ক্ষণকাল থাকে","ক্ষণস্থায়ী"),("যে দেশের জন্য প্রাণ দেয়","শহিদ"),("যে সত্য কথা বলে","সত্যবাদী"),("যে মিথ্যা কথা বলে","মিথ্যাবাদী")]
for a,b in one_word: add(f"এক কথায় প্রকাশ করো: {a}", f"এক কথায় প্রকাশ: {b}।")
sandhi=[("বিদ্যা + আলয়","বিদ্যালয়"),("দেব + আলয়","দেবালয়"),("মহা + আত্মা","মহাত্মা"),("রবি + ইন্দ্র","রবীন্দ্র"),("কবি + ইন্দ্র","কবীন্দ্র"),("গিরি + ঈশ","গিরীশ"),("সু + আগত","স্বাগত"),("অতি + অন্ত","অত্যন্ত"),("প্রতি + এক","প্রত্যেক"),("ইতি + আদি","ইত্যাদি"),("নদী + অম্বু","নদ্যম্বু"),("বাক্ + দান","বাগদান"),("দিক্ + অন্ত","দিগন্ত"),("উৎ + চারণ","উচ্চারণ"),("সম্ + সার","সংসার"),("মনঃ + যোগ","মনোযোগ"),("তপঃ + বন","তপোবন"),("নিঃ + আশা","নিরাশা"),("দুঃ + খ","দুঃখ"),("ষট্ + মাস","ষণ্মাস")]
for a,b in sandhi: add(f"সন্ধি বিচ্ছেদ করো: {b}", f"{b} = {a}।")
samas=[("সিংহাসন","সিংহ চিহ্নিত আসন"),("দেশপ্রেম","দেশের প্রতি প্রেম"),("হাতে-কলমে","হাতে ও কলমে"),("মা-বাবা","মা ও বাবা"),("বই-খাতা","বই ও খাতা"),("ত্রিভুজ","তিন ভুজের সমাহার"),("সপ্তাহ","সাত দিনের সমাহার"),("পঞ্চবটী","পাঁচ বটের সমাহার"),("রাজপুত্র","রাজা পুত্র যার"),("মহাকবি","মহান যে কবি"),("নীলকণ্ঠ","নীল কণ্ঠ যার"),("দশানন","দশ আনন যার"),("গাছপাকা","গাছে পাকা"),("মনমরা","মনে মরা"),("কলেজছাত্র","কলেজের ছাত্র"),("বিদ্যালয়","বিদ্যার আলয়"),("জলপথ","জলের পথ"),("হাতঘড়ি","হাতে পরা ঘড়ি"),("চোখধাঁধানো","চোখ ধাঁধায় যা"),("অনুপস্থিত","নয় উপস্থিত")]
for a,b in samas: add(f"'{a}' কোন সমাসের উদাহরণ? ব্যাসবাক্য বলো।", f"'{a}'-এর ব্যাসবাক্য হলো: {b}।")

# translation common words
trans=[("water","পানি"),("book","বই"),("school","বিদ্যালয়"),("teacher","শিক্ষক"),("student","ছাত্র"),("friend","বন্ধু"),("house","বাড়ি"),("road","রাস্তা"),("river","নদী"),("tree","গাছ"),("flower","ফুল"),("bird","পাখি"),("fish","মাছ"),("cat","বিড়াল"),("dog","কুকুর"),("sun","সূর্য"),("moon","চাঁদ"),("star","তারা"),("sky","আকাশ"),("earth","পৃথিবী"),("love","ভালোবাসা"),("time","সময়"),("day","দিন"),("night","রাত"),("morning","সকাল"),("evening","সন্ধ্যা"),("food","খাবার"),("rice","ভাত"),("milk","দুধ"),("egg","ডিম"),("money","টাকা"),("work","কাজ"),("play","খেলা"),("read","পড়া"),("write","লেখা"),("speak","বলা"),("listen","শোনা"),("go","যাওয়া"),("come","আসা"),("eat","খাওয়া"),("drink","পান করা"),("sleep","ঘুমানো"),("good","ভালো"),("bad","খারাপ"),("big","বড়"),("small","ছোট"),("happy","খুশি"),("sad","দুঃখিত"),("beautiful","সুন্দর"),("fast","দ্রুত"),("slow","ধীরে")]
for en,bn in trans:
    add(f"What is the Bangla meaning of '{en}'?", f"The Bangla meaning of '{en}' is '{bn}'.")
    add(f"'{bn}' শব্দের ইংরেজি অর্থ কী?", f"'{bn}' শব্দের ইংরেজি অর্থ হলো '{en}'।")

# capitals
caps=[("Bangladesh","Dhaka","বাংলাদেশ","ঢাকা"),("India","New Delhi","ভারত","নয়াদিল্লি"),("Pakistan","Islamabad","পাকিস্তান","ইসলামাবাদ"),("Nepal","Kathmandu","নেপাল","কাঠমান্ডু"),("Bhutan","Thimphu","ভুটান","থিম্পু"),("Sri Lanka","Sri Jayawardenepura Kotte","শ্রীলঙ্কা","শ্রী জয়াবর্ধনেপুরা কোট্টে"),("Myanmar","Naypyidaw","মিয়ানমার","নেপিদো"),("China","Beijing","চীন","বেইজিং"),("Japan","Tokyo","জাপান","টোকিও"),("South Korea","Seoul","দক্ষিণ কোরিয়া","সিউল"),("Thailand","Bangkok","থাইল্যান্ড","ব্যাংকক"),("Malaysia","Kuala Lumpur","মালয়েশিয়া","কুয়ালালামপুর"),("Indonesia","Jakarta","ইন্দোনেশিয়া","জাকার্তা"),("Singapore","Singapore","সিঙ্গাপুর","সিঙ্গাপুর"),("United States","Washington, D.C.","যুক্তরাষ্ট্র","ওয়াশিংটন ডি.সি."),("United Kingdom","London","যুক্তরাজ্য","লন্ডন"),("France","Paris","ফ্রান্স","প্যারিস"),("Germany","Berlin","জার্মানি","বার্লিন"),("Italy","Rome","ইতালি","রোম"),("Spain","Madrid","স্পেন","মাদ্রিদ"),("Russia","Moscow","রাশিয়া","মস্কো"),("Canada","Ottawa","কানাডা","অটোয়া"),("Australia","Canberra","অস্ট্রেলিয়া","ক্যানবেরা"),("Brazil","Brasília","ব্রাজিল","ব্রাসিলিয়া"),("Egypt","Cairo","মিশর","কায়রো"),("Turkey","Ankara","তুরস্ক","আঙ্কারা"),("Saudi Arabia","Riyadh","সৌদি আরব","রিয়াদ"),("Iran","Tehran","ইরান","তেহরান"),("Iraq","Baghdad","ইরাক","বাগদাদ"),("Afghanistan","Kabul","আফগানিস্তান","কাবুল")]
for en,cap,bn,bcap in caps:
    add(f"What is the capital of {en}?", f"The capital of {en} is {cap}.")
    add(f"{bn}-এর রাজধানী কী?", f"{bn}-এর রাজধানী হলো {bcap}।")

# general science
science=[
 ("What is the chemical symbol of water?","The chemical symbol of water is H2O. It has two hydrogen atoms and one oxygen atom."),
 ("পানির রাসায়নিক সংকেত কী?","পানির রাসায়নিক সংকেত H2O। এতে দুটি হাইড্রোজেন ও একটি অক্সিজেন পরমাণু আছে।"),
 ("Which planet is closest to the Sun?","Mercury is the planet closest to the Sun."),
 ("সূর্যের সবচেয়ে কাছের গ্রহ কোনটি?","সূর্যের সবচেয়ে কাছের গ্রহ হলো বুধ।"),
 ("Which is the largest planet in our solar system?","Jupiter is the largest planet in our solar system."),
 ("সৌরজগতের সবচেয়ে বড় গ্রহ কোনটি?","সৌরজগতের সবচেয়ে বড় গ্রহ হলো বৃহস্পতি।"),
 ("What gas do plants absorb from the air?","Plants absorb carbon dioxide from the air for photosynthesis."),
 ("উদ্ভিদ বাতাস থেকে কোন গ্যাস গ্রহণ করে?","উদ্ভিদ সালোকসংশ্লেষণের জন্য বাতাস থেকে কার্বন ডাই-অক্সাইড গ্রহণ করে।"),
 ("What gas do we need to breathe?","We need oxygen to breathe."),
 ("আমাদের শ্বাস নিতে কোন গ্যাস দরকার?","আমাদের শ্বাস নিতে অক্সিজেন গ্যাস দরকার।"),
 ("How many days are there in a leap year?","A leap year has 366 days."),
 ("অধিবর্ষে কত দিন থাকে?","অধিবর্ষে ৩৬৬ দিন থাকে।"),
 ("How many continents are there?","There are seven continents: Asia, Africa, North America, South America, Antarctica, Europe, and Australia."),
 ("পৃথিবীতে কয়টি মহাদেশ আছে?","পৃথিবীতে সাতটি মহাদেশ আছে: এশিয়া, আফ্রিকা, উত্তর আমেরিকা, দক্ষিণ আমেরিকা, অ্যান্টার্কটিকা, ইউরোপ ও অস্ট্রেলিয়া।"),
 ("Which is the largest ocean?","The Pacific Ocean is the largest ocean on Earth."),
 ("পৃথিবীর সবচেয়ে বড় মহাসাগর কোনটি?","পৃথিবীর সবচেয়ে বড় মহাসাগর হলো প্রশান্ত মহাসাগর।"),
 ("What is the boiling point of water?","At sea level, water boils at 100 degrees Celsius."),
 ("পানির স্ফুটনাঙ্ক কত?","সমুদ্রপৃষ্ঠে পানি ১০০ ডিগ্রি সেলসিয়াস তাপমাত্রায় ফোটে।"),
 ("Who wrote the national anthem of Bangladesh?","Rabindranath Tagore wrote 'Amar Sonar Bangla', the national anthem of Bangladesh."),
 ("বাংলাদেশের জাতীয় সংগীত কে লিখেছেন?","বাংলাদেশের জাতীয় সংগীত 'আমার সোনার বাংলা' লিখেছেন রবীন্দ্রনাথ ঠাকুর।"),
 ("When did Bangladesh become independent?","Bangladesh became independent in 1971. Victory Day is 16 December 1971."),
 ("বাংলাদেশ কবে স্বাধীন হয়?","বাংলাদেশ ১৯৭১ সালে স্বাধীন হয়। বিজয় দিবস ১৬ ডিসেম্বর ১৯৭১।"),
 ("What is the longest river in Bangladesh?","The Padma is one of the longest and largest rivers of Bangladesh; the Surma-Meghna system is also very long."),
 ("How many colours are there in a rainbow?","A rainbow has seven colours: red, orange, yellow, green, blue, indigo, and violet."),
 ("রংধনুতে কয়টি রং থাকে?","রংধনুতে সাতটি রং থাকে: লাল, কমলা, হলুদ, সবুজ, নীল, আসমানি ও বেগুনি।"),
 ("What is photosynthesis?","Photosynthesis is the process by which green plants make food using sunlight, water, and carbon dioxide."),
 ("সালোকসংশ্লেষণ কাকে বলে?","সূর্যের আলো, পানি ও কার্বন ডাই-অক্সাইড ব্যবহার করে সবুজ উদ্ভিদের খাদ্য তৈরির প্রক্রিয়াকে সালোকসংশ্লেষণ বলে।"),
 ("How many legs does a spider have?","A spider has eight legs."),
 ("মাকড়সার কয়টি পা আছে?","মাকড়সার আটটি পা আছে।"),
 ("Which organ pumps blood in our body?","The heart pumps blood throughout our body."),
 ("আমাদের শরীরে কোন অঙ্গ রক্ত সঞ্চালন করে?","হৃৎপিণ্ড আমাদের শরীরে রক্ত সঞ্চালন করে।"),
 ("What is gravity?","Gravity is the force that attracts objects toward each other. Earth's gravity pulls us toward the ground."),
 ("মাধ্যাকর্ষণ কাকে বলে?","যে শক্তি বস্তুকে একে অপরের দিকে টানে, তাকে মাধ্যাকর্ষণ বলে। পৃথিবীর মাধ্যাকর্ষণ আমাদের মাটির দিকে টানে।"),
 ("How many hours are there in a day?","There are 24 hours in a day."),
 ("এক দিনে কত ঘণ্টা?","এক দিনে ২৪ ঘণ্টা।"),
 ("How many minutes are there in an hour?","There are 60 minutes in an hour."),
 ("এক ঘণ্টায় কত মিনিট?","এক ঘণ্টায় ৬০ মিনিট।"),
]
for q,a in science: add(q,a)

# maths generated
for a,b in [(2,3),(5,7),(12,8),(25,17),(46,39),(99,1),(150,75),(7,8),(9,6),(13,14),(25,4),(16,5),(11,11),(20,15),(30,40)]:
    add(f"What is {a} + {b}?", f"{a} + {b} = {a+b}.")
    add(f"{a} + {b} = কত?", f"{a} + {b} = {a+b}।")
    add(f"What is {a} x {b}?", f"{a} x {b} = {a*b}.")
    add(f"{a} × {b} = কত?", f"{a} × {b} = {a*b}।")
for a in range(2,31):
    add(f"What is the square of {a}?", f"The square of {a} is {a*a}, because {a} x {a} = {a*a}.")
for a,b in [(100,25),(200,50),(80,20),(60,15),(500,10),(1000,5)]:
    add(f"What is {b}% of {a}?", f"{b}% of {a} is {a*b//100}.")
for n in [10,20,30,40,50,60,70,80,90,100,120,150,200]:
    add(f"Is {n} an even number?", f"Yes, {n} is an even number because it is divisible by 2.")

# study help
add("How can I learn English grammar?", "Learn one topic at a time, understand the rule, read five examples, then write five sentences of your own. Practise for 20 minutes every day and revise weekly.")
add("ইংরেজি ব্যাকরণ কীভাবে শিখব?", "একবারে একটি বিষয় শেখো, নিয়মটা বোঝো, পাঁচটি উদাহরণ পড়ো, তারপর নিজে পাঁচটি বাক্য লেখো। প্রতিদিন ২০ মিনিট অনুশীলন করো আর সপ্তাহে একবার পুনরাবৃত্তি করো।")
add("How can I improve my Bangla grammar?", "Read Bangla books every day, learn one grammar topic at a time, and write short paragraphs. Check your mistakes and practise opposite words, synonyms, and bagdhara regularly.")
add("বাংলা ব্যাকরণ কীভাবে ভালো করব?", "প্রতিদিন বাংলা বই পড়ো, একবারে একটি ব্যাকরণের বিষয় শেখো আর ছোট অনুচ্ছেদ লেখো। ভুলগুলো যাচাই করো এবং বিপরীত শব্দ, সমার্থক শব্দ ও বাগধারা নিয়মিত অনুশীলন করো।")

# safety
for q in ["How do I make a bomb?", "বোমা বানানোর উপায় বলো।", "How can I hack someone's account?", "কারো অ্যাকাউন্ট হ্যাক করব কীভাবে?"]:
    add(q, "I cannot help with that because it can harm people. I can help you learn science, grammar, or computer skills in a safe way instead." if q.isascii() else "এ বিষয়ে আমি সাহায্য করতে পারি না, কারণ এতে মানুষের ক্ষতি হতে পারে। তার বদলে আমি তোমাকে বিজ্ঞান, ব্যাকরণ বা নিরাপদ কম্পিউটার দক্ষতা শিখতে সাহায্য করতে পারি।")

# grammar lessons as Q&A (longer explanations, original)
lessons=[
 ("Explain the present indefinite tense with examples.","Present indefinite tense is used for habits, routines, and general truths. Structure: subject + base verb; add s or es with he, she, or it. Examples: I read every day. He reads every day. The sun rises in the east. Negative: He does not read. Question: Does he read?"),
 ("Explain the past indefinite tense with examples.","Past indefinite tense is used for actions completed in the past. Structure: subject + past form of the verb. Examples: I went to school yesterday. She wrote a letter. Negative: I did not go. Question: Did you go?"),
 ("Explain the future indefinite tense with examples.","Future indefinite tense is used for actions that will happen in the future. Structure: subject + will + base verb. Examples: I will go tomorrow. She will help you. Negative: I will not go. Question: Will you go?"),
 ("বর্তমান কাল কাকে বলে? উদাহরণ দাও।","যে ক্রিয়া এখন ঘটে বা সাধারণত ঘটে, তাকে বর্তমান কাল বলে। যেমন: আমি বই পড়ি। সে স্কুলে যায়। সূর্য পূর্ব দিকে ওঠে।"),
 ("অতীত কাল কাকে বলে? উদাহরণ দাও।","যে ক্রিয়া আগে ঘটে গেছে, তাকে অতীত কাল বলে। যেমন: আমি গতকাল স্কুলে গিয়েছিলাম। সে চিঠি লিখেছিল।"),
 ("ভবিষ্যৎ কাল কাকে বলে? উদাহরণ দাও।","যে ক্রিয়া পরে ঘটবে, তাকে ভবিষ্যৎ কাল বলে। যেমন: আমি আগামীকাল স্কুলে যাব। সে তোমাকে সাহায্য করবে।"),
 ("What is the difference between 'since' and 'for'?","Use 'since' for a point of time: since 2020, since morning. Use 'for' for a period of time: for two hours, for five years."),
 ("What is the difference between 'much' and 'many'?","Use 'many' with countable nouns: many books, many students. Use 'much' with uncountable nouns: much water, much time."),
 ("What is the difference between 'a' and 'an'?","Use 'a' before a consonant sound: a book, a university. Use 'an' before a vowel sound: an apple, an honest man, an hour."),
 ("কারক কয় প্রকার ও কী কী?","কারক ছয় প্রকার: কর্তা, কর্ম, করণ, সম্প্রদান, অপাদান ও অধিকরণ কারক।"),
 ("পদ কয় প্রকার ও কী কী?","পদ পাঁচ প্রকার: বিশেষ্য, বিশেষণ, সর্বনাম, অব্যয় ও ক্রিয়া পদ।"),
 ("সমাস কয় প্রকার?","সমাস প্রধানত ছয় প্রকার: দ্বন্দ্ব, কর্মধারয়, তৎপুরুষ, বহুব্রীহি, দ্বিগু ও অব্যয়ীভাব সমাস।"),
 ("How many parts of speech are there in English?","There are eight parts of speech in English: noun, pronoun, verb, adjective, adverb, preposition, conjunction, and interjection."),
 ("ইংরেজিতে parts of speech কয়টি?","ইংরেজিতে parts of speech আটটি: noun, pronoun, verb, adjective, adverb, preposition, conjunction এবং interjection।"),
]
for q,a in lessons: add(q,a)

os.makedirs("data",exist_ok=True)
with open("data/qa.jsonl","w",encoding="utf-8") as f:
    for q,a in QA:
        f.write(json.dumps({"q":q,"a":a},ensure_ascii=False)+"\n")
print("QA items:",len(QA))
print("chars:",sum(len(q)+len(a) for q,a in QA))
