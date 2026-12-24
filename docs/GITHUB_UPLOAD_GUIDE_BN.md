# GitHub-এ Upload করার Guide (বাংলা)

Developer: Rakib Hasan Rimon

## কোনটা কোথায় যাবে

- **Repository-তে যাবে:** এই ZIP-এর ভেতরের সব ফাইল
  (code, README, MODEL_CARD, docs, screenshots, training code)।
- **Releases-এ যাবে:** শুধু `weights.npz` model file-টা
  (প্রায় 100 MB)। এটা repository-তে সরাসরি দিও না।
- **কোথাও যাবে না:** `data/` folder, API key, admin password,
  নিজের real IP। এগুলো কখনো GitHub-এ দিও না।

## ধাপ 1: Repository বানাও

1. github.com-এ login করো।
2. ওপরে ডানদিকে **+** চাপ দিয়ে **New repository** নাও।
3. Repository name দাও: `Auraltyx-Chat`
4. Description দাও:
   `Auraltyx AI 100M - a 99,539,968-parameter Bangla + English AI model trained from scratch, running fully on your own computer. Developed by Rakib Hasan Rimon.`
5. **Public** রাখো। নিচের checkbox-গুলো (README, .gitignore, licence)
   **খালি রাখো**, কারণ আমাদের ZIP-এ সব already আছে।
6. **Create repository** চাপ দাও।

## ধাপ 2: ফাইল upload করো

1. এই ZIP-টা computer-এ unzip করো।
2. GitHub repository page-এ **uploading an existing file** link-এ
   click করো (অথবা **Add file → Upload files**)।
3. Unzip করা **Auraltyx-Chat folder-এর ভেতরের সব ফাইল আর folder**
   একসাথে drag করে upload box-এ ছেড়ে দাও।
   খেয়াল রাখো: বাইরের folder-টা নয়, ভেতরের ফাইলগুলো দেবে,
   যাতে README.md repository-র প্রথম page-এই দেখা যায়।
4. নিচে Commit message লেখো:
   `Auraltyx Chat - Auraltyx AI 100M first release`
5. **Commit changes** চাপ দাও।

## ধাপ 3: Model file Releases-এ দাও

1. Repository page-এর ডানদিকে **Releases → Create a new release**।
2. Tag দাও: `v1.0.0`
3. Title দাও: `Auraltyx AI 100M v1.0.0`
4. Description-এ লেখো model-এর তথ্য আর এই লাইনটা:
   `Download weights.npz and put it in the model/ folder, then run START.bat. Developed by Rakib Hasan Rimon.`
5. **Attach binaries** box-এ তোমার PC থেকে `weights.npz`
   file-টা drag করে দাও। এটা তোমার চালু app-এর
   `model` folder-এ আছে।
6. **Publish release** চাপ দাও।

## ধাপ 4: শেষ check

1. Repository-র প্রথম page-এ README সুন্দরভাবে দেখাচ্ছে কিনা দেখো।
2. কোথাও API key, password বা `data/` folder উঠেছে কিনা দেখো।
   উঠলে সঙ্গে সঙ্গে delete করে key revoke করে নতুন key বানাও।
3. Repository link-টা তোমার website আর Facebook post-এ দিতে পারো।

মনে রেখো: GitHub-এ দিলে যে কেউ code download করতে পারবে।
Licence-এ তোমার নাম আর শর্ত লেখা আছে, কিন্তু copy পুরোপুরি
আটকানো যায় না। এই সিদ্ধান্তটা জেনে-বুঝে নাও।
