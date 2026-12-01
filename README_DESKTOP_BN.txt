PERSONAL FINANCE TRACKER — WINDOWS DESKTOP APP

এই প্যাকেজ থেকে Windows-এর জন্য আলাদা MyFinance.exe তৈরি হবে। Build করার সময় ইন্টারনেট লাগবে, কারণ Python package ডাউনলোড হবে। একবার exe তৈরি হলে সাধারণ ব্যবহারে Terminal/VS Code চালু রাখতে হবে না।

যা লাগবে:
- Windows 10/11
- Python 3.11 বা নতুন সংস্করণ (python.org থেকে)
- Microsoft Edge WebView2 Runtime (বেশিরভাগ Windows 10/11 PC-তে আগে থেকেই থাকে)

Build করার নিয়ম:
1. ZIP Extract করো।
2. build_windows.bat-এ double-click করো।
3. প্রথমবার package install ও build হতে কিছু সময় লাগবে।
4. কাজ শেষ হলে dist ফোল্ডারের MyFinance.exe তৈরি হবে।
5. MyFinance.exe Desktop-এ copy করো অথবা Right-click > Show more options > Send to > Desktop (create shortcut)।
6. এরপর Desktop-এর MyFinance shortcut-এ double-click করলেই আলাদা app window খুলবে। Terminal/VS Code দরকার হবে না।

ডেটা:
- এই app-এর data pywebview/Edge WebView2-এর local browser storage-এ থাকে।
- পুরোনো Edge-installed PWA-তে থাকা IndexedDB data নতুন desktop exe-তে নিজে থেকে আসবে না। নতুন exe প্রথমবার চালুর আগে পুরোনো app থেকে Settings & Backup-এ গিয়ে JSON Backup Export করো। নতুন app-এ Restore করো।
- নিয়মিত Backup রাখবে।

সমস্যা হলে:
- WebView2 Runtime missing দেখালে Microsoft Edge WebView2 Runtime install করো।
- Windows SmartScreen সতর্কতা এলে শুধু নিজের তৈরি exe হলে এবং build source বিশ্বাস করলে Run anyway বেছে নেবে।
- Build করার সময় কোনো error এলে screenshot পাঠাও।
