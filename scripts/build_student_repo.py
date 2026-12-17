#!/usr/bin/env python3
"""Dựng bản repo cho HỌC VIÊN từ repo giảng viên (repo này).

Bản học viên:
  - GIỮ: CLAUDE.md, hook, 5 slash command, skill fr-standard (template/rubric/glossary/ví dụ), inputs/,
         scripts/, hướng dẫn sử dụng, evals/README.md.
  - THAY agent hoàn chỉnh bằng bộ khung (giữ frontmatter, bỏ prompt) vì học viên phải tự viết ở module 3-7.
  - BỎ: runs/ (đáp án đã chạy), evals/*/gold, evals/*/expected-gaps.md, docs/giao-an/ (có đáp án).
  - TẠO: README.md học viên, bai-tap.md (đề bài + tiêu chí, đã cắt đáp án).

Dùng:
  python scripts/build_student_repo.py <thư-mục-đích>            # đích phải chưa tồn tại
  python scripts/build_student_repo.py <thư-mục-đích> --update   # cập nhật repo học viên đã có (kể cả có .git):
                                                                  # chỉ GHI ĐÈ file sinh ra, KHÔNG xóa gì; liệt kê file thừa để bạn tự xử lý
"""
import re
import shutil
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent

COPY_FILES = [
    "CLAUDE.md",
    ".claude/settings.json",
    "docs/huong-dan-su-dung.md",
    "evals/README.md",
    "scripts/validate_fr.py",
    "scripts/export_jira.py",
]
COPY_DIRS = [".claude/commands", ".claude/skills", "inputs", "mau"]

# agent -> (module, file output)
AGENTS = {
    "intake": ("Module 3", "runs/<run>/sources.md"),
    "extractor": ("Module 3", "runs/<run>/model.yaml"),
    "gap-hunter": ("Module 4", "runs/<run>/questions.md"),
    "decomposer": ("Module 5", "runs/<run>/backlog.yaml"),
    "fr-writer": ("Module 6", "runs/<run>/fr/FR-xxx.md"),
    "critic": ("Module 7", "runs/<run>/review.md"),
    "consistency": ("Module 7", "runs/<run>/consistency.md"),
    "exporter": ("Module 8", "runs/<run>/export/"),
}

INPUT_HINT = {
    "intake": "Dữ liệu thô nằm ở `inputs/<tên-case>/` (KHÔNG phải `runs/`); đường dẫn do lệnh `/ba-run <run> <đường-dẫn>` truyền vào.",
    "extractor": "`runs/<run>/sources.md`.",
    "gap-hunter": "`runs/<run>/model.yaml` (và `sources.md` để trích nguồn).",
}

STUB_BODY = """# {name}: BỘ KHUNG, bạn tự viết prompt ({module})

> Frontmatter ở trên là hợp đồng của agent này. Phần dưới đây bạn phải tự điền. Chưa điền thì `/ba-run` sẽ không cho kết quả đúng.
> Sau khi sửa file agent, **khởi động lại phiên Claude Code**: định nghĩa agent chỉ được nạp lúc khởi động phiên.

## Vai trò
TODO: một câu, bạn là ai và chịu trách nhiệm điều gì.

## Input
{inp}
TODO: nêu rõ file nào bạn được đọc và bạn KHÔNG được đọc gì khác.

## Output
Một file duy nhất: `{out}`
TODO: định dạng bắt buộc (cột, trường, đánh số ID).

## Quy tắc bắt buộc
TODO: đọc `CLAUDE.md` mục "Quy tắc bất biến" và chép lại những điều áp dụng cho agent này.

## KHÔNG được làm
TODO: ít nhất 3 điều (module 1 yêu cầu mỗi agent có phần này).
"""


def stub_agent(src: Path, dst: Path, module: str, out: str) -> None:
    text = src.read_text(encoding="utf-8")
    m = re.match(r"(?s)---\n(.*?)\n---\n", text)
    if not m:
        raise SystemExit(f"{src}: không có frontmatter")
    name = src.stem
    dst.write_text(f"---\n{m.group(1)}\n---\n\n" + STUB_BODY.format(name=name, module=module, out=out, inp=INPUT_HINT.get(name, "File do agent trước ghi dưới `runs/<run>/` (xem pipeline trong `CLAUDE.md`).")), encoding="utf-8")


# --- bài tập: cắt phần đáp án --------------------------------------------------------------
DROP_PREFIX = (
    "**Đáp án tham chiếu", "**Điều cần bắt", "**Bẫy", "**Lưu ý giảng viên", "**Cảnh báo đạo đức",
    "**Số tham chiếu", "**Bài tập NFR", "**Đề bài (5) gợi ý", "**Đề mở rộng",
)

REPLACE = [
    (" (xem `runs/case4/fr/FR-014.md`)", " (giảng viên sẽ phát ví dụ ở cuối module)"),
    ("Chạy trên case 4: lưu vĩnh viễn", "Chạy trên case 4 (inputs/case4-traps): lưu vĩnh viễn"),
    ("chấm bằng `evals/case1/expected-gaps.md`", "chấm bằng đáp án chuẩn do giảng viên phát khi nộp bài"),
]


def student_exercises(src: Path) -> str:
    out, skip_bullets = [], False
    for line in src.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if skip_bullets:
            if s.startswith("- ") or s == "":
                if s == "":
                    skip_bullets = False
                continue
            skip_bullets = False
        if s.startswith(DROP_PREFIX):
            if s.startswith("**Điều cần bắt"):
                skip_bullets = True
            continue
        for a, b in REPLACE:
            line = line.replace(a, b)
        out.append(line)
    text = "\n".join(out)
    # thay phần mở đầu dành cho giảng viên
    head_end = text.index("\n---\n")
    intro = (
        "# Bài tập và tiêu chí theo module\n\n"
        "Mỗi module có **Đề bài** và **Tiêu chí**. Tiêu chí đánh dấu ★ là bắt buộc. "
        "Module đạt khi đạt mọi tiêu chí ★ và ít nhất một nửa số tiêu chí còn lại.\n\n"
        "> Chỉ dùng dữ liệu mẫu hoặc dữ liệu **đã ẩn danh**. Không dán dữ liệu khách hàng thật vào `inputs/`.\n"
    )
    return intro + text[head_end:] + "\n"


STUDENT_README = """# Bộ công cụ multi-agent cho BA (bản học viên)

Pipeline biến yêu cầu thô (email, biên bản họp, chat) thành ticket Functional Requirement và file Jira CSV,
chạy bằng **Claude Code với tài khoản subscription** (không cần API key).

## Bạn có gì, và bạn phải tự làm gì
| Có sẵn | Bạn tự viết (theo module) |
|---|---|
| `CLAUDE.md`, hook, 5 slash command | 8 agent trong `.claude/agents/` (hiện là bộ khung): intake, extractor (M3), gap-hunter (M4), decomposer (M5), fr-writer (M6), critic, consistency (M7), exporter (M8) |
| Skill `fr-standard`: template, rubric, glossary, ví dụ tốt/xấu | Tùy chỉnh template/rubric/glossary theo tổ chức của bạn (M2) |
| `scripts/validate_fr.py`, `scripts/export_jira.py` | Một kiểm tra mới cho validator (M7) |
| 4 bộ đầu vào ở `inputs/` | Một yêu cầu thật **đã ẩn danh** làm capstone |
| Thư mục `mau/`: mẫu **định dạng** `sources.md` và `model.yaml` trên một tình huống riêng, và bảng "quy tắc nào cho agent nào" trong `CLAUDE.md` | Nội dung cho case của bạn (đừng chép nội dung mẫu) |

Đề bài và tiêu chí chấm: [bai-tap.md](bai-tap.md). Cách dùng tool: [docs/huong-dan-su-dung.md](docs/huong-dan-su-dung.md).

## Bắt đầu
1. Cài Claude Code, `/login` bằng tài khoản subscription. **Không** đặt `ANTHROPIC_API_KEY`.
2. Mở thư mục này trong Claude Code. Làm Module 0.
3. Mỗi lần sửa file trong `.claude/agents/`, **khởi động lại phiên** rồi mới chạy lại.

## Quy tắc
- Chỉ dùng dữ liệu mẫu hoặc dữ liệu đã ẩn danh.
- Đáp án trong `answers.md` của bạn là quyết định thật của người có thẩm quyền, hoặc phải ghi rõ là **giả định để test**.
- Quota subscription có hạn: ưu tiên chạy 1-2 ticket, không chạy cả backlog.
- Một số ví dụ trong hướng dẫn nhắc `runs/refund-case1`: thư mục đó **không có** trong bản học viên, hãy dùng tên run của bạn.
"""

GUIDE_NOTE = (
    "> **Bản học viên:** các agent trong `.claude/agents/` là bộ khung, bạn tự viết ở module 3-8. "
    "Ví dụ nhắc `runs/refund-case1` là kết quả của bản giảng viên và không có trong repo này.\n\n"
)


def build(dst: Path) -> None:
    dst.mkdir(parents=True)
    for f in COPY_FILES:
        (dst / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, dst / f)
    for d in COPY_DIRS:
        shutil.copytree(ROOT / d, dst / d, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))

    (dst / ".claude/agents").mkdir(parents=True, exist_ok=True)
    for name, (module, out) in AGENTS.items():
        stub_agent(ROOT / ".claude/agents" / f"{name}.md", dst / ".claude/agents" / f"{name}.md", module, out)

    # bad-FR: cắt chú thích lỗi để học viên tự tìm (module 2); bản có chú thích do giảng viên phát sau
    bad = dst / ".claude/skills/fr-standard/examples/bad-FR.md"
    kept = []
    for line in bad.read_text(encoding="utf-8").splitlines():
        if line.startswith("Các lỗi:"):
            continue
        kept.append(line.split("←")[0].rstrip() if "←" in line else line)
    kept[0] = "# Ví dụ XẤU (bài tập module 2: tự tìm lỗi; giảng viên phát bản có chú thích sau)"
    bad.write_text("\n".join(kept) + "\n", encoding="utf-8")
    skill = dst / ".claude/skills/fr-standard/SKILL.md"
    skill.write_text(skill.read_text(encoding="utf-8").replace(
        "ticket tệ kèm chú thích lỗi (để tránh)", "ticket tệ, chưa có chú thích (bạn tự tìm lỗi ở module 2)"), encoding="utf-8")
    ev = dst / "evals/README.md"
    ev.write_text(ev.read_text(encoding="utf-8").rstrip("\n") +
        "\n\n> **Bản học viên:** các file `gold/` và `expected-gaps.md` được giảng viên phát khi nộp bài, không có sẵn trong repo này.\n", encoding="utf-8")

    (dst / "runs").mkdir()
    (dst / "runs/.gitkeep").write_text("", encoding="utf-8")

    guide = dst / "docs/huong-dan-su-dung.md"
    g = guide.read_text(encoding="utf-8")
    first_nl = g.index("\n") + 1
    guide.write_text(g[:first_nl] + "\n" + GUIDE_NOTE + g[first_nl:], encoding="utf-8")

    (dst / ".gitignore").write_text("__pycache__/\n*.pyc\n.claude/settings.local.json\n.env\n.env.*\n", encoding="utf-8")
    (dst / ".gitattributes").write_text("* text=auto eol=lf\n", encoding="utf-8")
    (dst / "README.md").write_text(STUDENT_README, encoding="utf-8")
    (dst / "bai-tap.md").write_text(
        student_exercises(ROOT / "docs/giao-an/bai-tap-va-cham-diem.md"), encoding="utf-8"
    )


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    update = "--update" in sys.argv[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    dst = Path(args[0]).resolve()
    if ROOT in dst.parents or dst == ROOT:
        print("Thư mục đích không được nằm trong repo giảng viên.")
        return 1
    if not update:
        if dst.exists():
            print(f"Thư mục đích đã tồn tại: {dst}. Chọn đường dẫn mới, hoặc dùng --update để cập nhật repo đã có.")
            return 1
        build(dst)
        print(f"Đã dựng bản học viên: {dst}")
        return 0
    if not dst.exists():
        print(f"--update cần thư mục đã tồn tại: {dst}")
        return 1
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td) / "build"
        build(tmp)
        new = {p.relative_to(tmp) for p in tmp.rglob("*") if p.is_file()}
        changed = 0
        for rel in sorted(new):
            src, tgt = tmp / rel, dst / rel
            if not tgt.exists() or tgt.read_bytes() != src.read_bytes():
                tgt.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, tgt)
                changed += 1
        stale = sorted(
            str(p.relative_to(dst)) for p in dst.rglob("*")
            if p.is_file() and ".git" not in p.relative_to(dst).parts and p.relative_to(dst) not in new
            and p.name not in (".gitignore", ".gitattributes")
        )
    print(f"Đã cập nhật {changed} file trong {dst}")
    if stale:
        print("File có trong repo học viên nhưng KHÔNG còn sinh ra (chưa xóa, hãy tự xem xét):")
        for s in stale:
            print("  -", s)
    return 0


if __name__ == "__main__":
    sys.exit(main())
