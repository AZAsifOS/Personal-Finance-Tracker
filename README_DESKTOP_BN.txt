PERSONAL FINANCE TRACKER — WINDOWS DESKTOP APP

এই আপডেটের মূল সমাধান:
আগের Desktop App-এ pywebview-এর private mode চালু ছিল। ফলে অ্যাপ বন্ধ করলে IndexedDB-সহ browser storage মুছে যেতে পারত। এখন private mode বন্ধ করা হয়েছে এবং WebView-এর ডেটা Windows-এর স্থায়ী AppData ফোল্ডারে রাখা হবে।

ডেটা কোথায় থাকবে:
%LOCALAPPDATA%\\MyFinance\\WebViewData

Build করার নিয়ম:
1. ZIP Extract করো।
2. build_windows.bat-এ double-click করো।
3. প্রথমবার package install ও build হতে কিছু সময় লাগবে।
4. কাজ শেষ হলে dist ফোল্ডারের MyFinance.exe তৈরি হবে।
5. নতুন MyFinance.exe Desktop-এ copy করো অথবা shortcut তৈরি করো।
6. এরপর নতুন EXE চালালে অ্যাপ বন্ধ/PC Restart করার পরও নতুন করে যোগ করা তথ্য থাকবে।

গুরুত্বপূর্ণ:
- পুরোনো EXE-টি ব্যবহার কোরো না; নতুন ZIP থেকে আবার build করতে হবে।
- আগে Browser/PWA-তে তথ্য দিয়ে থাকলে Settings & Backup থেকে JSON Backup Export করে নতুন Desktop App-এ Restore করো। Browser/PWA এবং Desktop App-এর storage আলাদা।
- নিয়মিত Settings & Backup থেকে backup export করে নিরাপদ জায়গায় রাখবে।
- এই অ্যাপ এখনও Local-only; একাধিক device-এর মধ্যে automatic cloud sync নেই।

সমস্যা হলে:
নতুন EXE চালিয়ে একটি test transaction যোগ করো, app বন্ধ করে আবার চালু করো। তথ্য থাকলে persistence ঠিক হয়েছে।
