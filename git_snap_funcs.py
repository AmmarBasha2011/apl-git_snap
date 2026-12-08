"""مولّد تلقائياً — مكتبة git_snap لـ APL.

مكتبة gitsnap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gitsnap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GIT_SNAP_FUNCS = {
    "جيتسناب_كور_أنواع_سنابشوت": "gitsnap.core.types.Snapshot",
    "جيتسناب_كور_إعداد_جلب_إعداد_دير": "gitsnap.core.config.get_config_dir",
    "جيتسناب_كور_إعداد_جلب_إعداد_ملف": "gitsnap.core.config.get_config_file",
    "جيتسناب_كور_إعداد_حمّل_إعداد": "gitsnap.core.config.load_config",
    "جيتسناب_كور_إعداد_ساف_إعداد": "gitsnap.core.config.save_config",
    "جيتسناب_كور_جيت_بوش_بوش_سنابشوت": "gitsnap.core.git_push.push_snapshot",
    "جيتسناب_كور_جيت_بوش_بول_فروم_ريموت": "gitsnap.core.git_push.pull_from_remote",
    "جيتسناب_كور_جيت_بوش_تزامن_ويث_ريموت": "gitsnap.core.git_push.sync_with_remote",
    "جيتسناب_كور_جيت_ريبو_تجاهل_تشانجيس": "gitsnap.core.git_repo.discard_changes",
    "جيتسناب_كور_جيت_ريبو_تشيك_ريبو_ريدي": "gitsnap.core.git_repo.check_repo_ready",
    "جيتسناب_كور_جيت_ريبو_جلب_جيت_وسير_اسم": "gitsnap.core.git_repo.get_git_user_name",
    "جيتسناب_كور_جيت_ريبو_جلب_جيت_وسير_يميل": "gitsnap.core.git_repo.get_git_user_email",
    "جيتسناب_كور_جيت_ريبو_هل_جيت_ريبو": "gitsnap.core.git_repo.is_git_repo",
    "جيتسناب_كور_جيت_ريبو_ينسور_عند_برانتش": "gitsnap.core.git_repo.ensure_on_branch",
    "جيتسناب_كور_جيت_ريبو_ينيت_ريبو": "gitsnap.core.git_repo.init_repo",
    "جيتسناب_كور_جيت_ريبو_ينيتياليز_اند_سيتوب_ريبو": "gitsnap.core.git_repo.initialize_and_setup_repo",
    "جيتسناب_كور_سنابشوتس_احذف_سنابشوت": "gitsnap.core.snapshots.delete_snapshot",
    "جيتسناب_كور_سنابشوتس_جلب_سنابشوت_تري": "gitsnap.core.snapshots.get_snapshot_tree",
    "جيتسناب_كور_سنابشوتس_جلب_كورينت_سنابشوت_تاج": "gitsnap.core.snapshots.get_current_snapshot_tag",
    "جيتسناب_كور_سنابشوتس_جلب_ملف_كونتينت_فروم_سنابشوت": "gitsnap.core.snapshots.get_file_content_from_snapshot",
    "جيتسناب_كور_سنابشوتس_حدّث_سنابشوت_ميتاداتا": "gitsnap.core.snapshots.update_snapshot_metadata",
    "جيتسناب_كور_سنابشوتس_ريستور_سنابشوت": "gitsnap.core.snapshots.restore_snapshot",
    "جيتسناب_كور_سنابشوتس_رينام_سنابشوت": "gitsnap.core.snapshots.rename_snapshot",
    "جيتسناب_كور_سنابشوتس_رينام_سنابشوت_تاج": "gitsnap.core.snapshots.rename_snapshot_tag",
    "جيتسناب_كور_سنابشوتس_ساف_سنابشوت": "gitsnap.core.snapshots.save_snapshot",
    "جيتسناب_كور_سنابشوتس_قائمة_سنابشوتس": "gitsnap.core.snapshots.list_snapshots",
    "جيتسناب_كور_سنابشوتس_كومبار_سنابشوت_ويث_لوكال": "gitsnap.core.snapshots.compare_snapshot_with_local",
    "جيتسناب_كور_سنابشوتس_كومبار_سنابشوت_ويث_لوكال_سيد_حسب_سيد": "gitsnap.core.snapshots.compare_snapshot_with_local_side_by_side",
    "جيتسناب_كور_سنابشوتس_كومبار_سنابشوتس": "gitsnap.core.snapshots.compare_snapshots",
    "جيتسناب_كور_سنابشوتس_كومبار_سنابشوتس_سيد_حسب_سيد": "gitsnap.core.snapshots.compare_snapshots_side_by_side",
    "جيتسناب_كور_سنابشوتس_يكسبورت_سنابشوت": "gitsnap.core.snapshots.export_snapshot",
    "جيتسناب_كور_سنابشوتس_يمبورت_سنابشوت": "gitsnap.core.snapshots.import_snapshot",
    "جيتسناب_كور_يرورس_جيت_ريبوسيتوري_خطأ": "gitsnap.core.errors.GitRepositoryError",
    "جيتسناب_كور_يرورس_جيت_سناب_خطأ": "gitsnap.core.errors.GitSnapError",
    "جيتسناب_كور_يرورس_ريبوسيتوري_نوت_ينيتياليزيد_خطأ": "gitsnap.core.errors.RepositoryNotInitializedError",
    "جيتسناب_كور_يرورس_نو_تشانجيس_خطأ": "gitsnap.core.errors.NoChangesError",
}

GIT_SNAP_CONSTS = {
}

IMPORT_MODULES = ['gitsnap', 'gitsnap.core.config', 'gitsnap.core.errors', 'gitsnap.core.git_push', 'gitsnap.core.git_repo', 'gitsnap.core.snapshots', 'gitsnap.core.types']
IMPORT_CHECK = r"(?<![\w.])(?:gitsnap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GIT_SNAP_HELP = [
    "# git_snap - مكتبة gitsnap للغة APL",
]

_GIT_SNAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _git_snap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GIT_SNAP_CONSTS:
        return GIT_SNAP_CONSTS[word]
    if word in GIT_SNAP_FUNCS:
        return GIT_SNAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GIT_SNAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GIT_SNAP_TOKEN.sub(_git_snap_replace, text)
