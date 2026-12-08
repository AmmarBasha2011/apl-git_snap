# مكتبة git_snap للغة APL

مكتبة gitsnap للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gitsnap`.

## التثبيت

```
عمار مكتبة تحميل git_snap
```

أو من داخل مشروعك:

```apl
استورد gitsnap
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gitsnap`، فلازم تكون متسطبة:

```
pip install git-snap
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيتسناب_كور_أنواع_سنابشوت` | `gitsnap.core.types.Snapshot` | دالة |
| `جيتسناب_كور_إعداد_جلب_إعداد_دير` | `gitsnap.core.config.get_config_dir` | دالة |
| `جيتسناب_كور_إعداد_جلب_إعداد_ملف` | `gitsnap.core.config.get_config_file` | دالة |
| `جيتسناب_كور_إعداد_حمّل_إعداد` | `gitsnap.core.config.load_config` | دالة |
| `جيتسناب_كور_إعداد_ساف_إعداد` | `gitsnap.core.config.save_config` | دالة |
| `جيتسناب_كور_جيت_بوش_بوش_سنابشوت` | `gitsnap.core.git_push.push_snapshot` | دالة |
| `جيتسناب_كور_جيت_بوش_بول_فروم_ريموت` | `gitsnap.core.git_push.pull_from_remote` | دالة |
| `جيتسناب_كور_جيت_بوش_تزامن_ويث_ريموت` | `gitsnap.core.git_push.sync_with_remote` | دالة |
| `جيتسناب_كور_جيت_ريبو_تجاهل_تشانجيس` | `gitsnap.core.git_repo.discard_changes` | دالة |
| `جيتسناب_كور_جيت_ريبو_تشيك_ريبو_ريدي` | `gitsnap.core.git_repo.check_repo_ready` | دالة |
| `جيتسناب_كور_جيت_ريبو_جلب_جيت_وسير_اسم` | `gitsnap.core.git_repo.get_git_user_name` | دالة |
| `جيتسناب_كور_جيت_ريبو_جلب_جيت_وسير_يميل` | `gitsnap.core.git_repo.get_git_user_email` | دالة |
| `جيتسناب_كور_جيت_ريبو_هل_جيت_ريبو` | `gitsnap.core.git_repo.is_git_repo` | دالة |
| `جيتسناب_كور_جيت_ريبو_ينسور_عند_برانتش` | `gitsnap.core.git_repo.ensure_on_branch` | دالة |
| `جيتسناب_كور_جيت_ريبو_ينيت_ريبو` | `gitsnap.core.git_repo.init_repo` | دالة |
| `جيتسناب_كور_جيت_ريبو_ينيتياليز_اند_سيتوب_ريبو` | `gitsnap.core.git_repo.initialize_and_setup_repo` | دالة |
| `جيتسناب_كور_سنابشوتس_احذف_سنابشوت` | `gitsnap.core.snapshots.delete_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_جلب_سنابشوت_تري` | `gitsnap.core.snapshots.get_snapshot_tree` | دالة |
| `جيتسناب_كور_سنابشوتس_جلب_كورينت_سنابشوت_تاج` | `gitsnap.core.snapshots.get_current_snapshot_tag` | دالة |
| `جيتسناب_كور_سنابشوتس_جلب_ملف_كونتينت_فروم_سنابشوت` | `gitsnap.core.snapshots.get_file_content_from_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_حدّث_سنابشوت_ميتاداتا` | `gitsnap.core.snapshots.update_snapshot_metadata` | دالة |
| `جيتسناب_كور_سنابشوتس_ريستور_سنابشوت` | `gitsnap.core.snapshots.restore_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_رينام_سنابشوت` | `gitsnap.core.snapshots.rename_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_رينام_سنابشوت_تاج` | `gitsnap.core.snapshots.rename_snapshot_tag` | دالة |
| `جيتسناب_كور_سنابشوتس_ساف_سنابشوت` | `gitsnap.core.snapshots.save_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_قائمة_سنابشوتس` | `gitsnap.core.snapshots.list_snapshots` | دالة |
| `جيتسناب_كور_سنابشوتس_كومبار_سنابشوت_ويث_لوكال` | `gitsnap.core.snapshots.compare_snapshot_with_local` | دالة |
| `جيتسناب_كور_سنابشوتس_كومبار_سنابشوت_ويث_لوكال_سيد_حسب_سيد` | `gitsnap.core.snapshots.compare_snapshot_with_local_side_by_side` | دالة |
| `جيتسناب_كور_سنابشوتس_كومبار_سنابشوتس` | `gitsnap.core.snapshots.compare_snapshots` | دالة |
| `جيتسناب_كور_سنابشوتس_كومبار_سنابشوتس_سيد_حسب_سيد` | `gitsnap.core.snapshots.compare_snapshots_side_by_side` | دالة |
| `جيتسناب_كور_سنابشوتس_يكسبورت_سنابشوت` | `gitsnap.core.snapshots.export_snapshot` | دالة |
| `جيتسناب_كور_سنابشوتس_يمبورت_سنابشوت` | `gitsnap.core.snapshots.import_snapshot` | دالة |
| `جيتسناب_كور_يرورس_جيت_ريبوسيتوري_خطأ` | `gitsnap.core.errors.GitRepositoryError` | دالة |
| `جيتسناب_كور_يرورس_جيت_سناب_خطأ` | `gitsnap.core.errors.GitSnapError` | دالة |
| `جيتسناب_كور_يرورس_ريبوسيتوري_نوت_ينيتياليزيد_خطأ` | `gitsnap.core.errors.RepositoryNotInitializedError` | دالة |
| `جيتسناب_كور_يرورس_نو_تشانجيس_خطأ` | `gitsnap.core.errors.NoChangesError` | دالة |
