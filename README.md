# BA Multi-Agent Starter — từ yêu cầu thô đến ticket FR đầy đủ

Repo starter cho khóa "Xây tool multi-agent cho BA" bằng **Claude Code** (đăng nhập bằng subscription Pro/Max, không cần API key).

📖 **Hướng dẫn sử dụng:** [docs/huong-dan-su-dung.md](docs/huong-dan-su-dung.md) · **Giáo án:** [docs/giao-an/](docs/giao-an/README.md)

## Pipeline

```
inputs/ ─▶ intake ─▶ extractor ─▶ gap-hunter ══⏸ CHECKPOINT 1 (bạn trả lời câu hỏi)
        ─▶ decomposer ══⏸ CHECKPOINT 2 (bạn duyệt backlog)
        ─▶ fr-writer (song song) ─▶ critic ─▶ (sửa ≤ 2 vòng) ─▶ consistency
        ─▶ exporter ─▶ Jira CSV + traceability + open-questions
```

| Agent | Model | Việc | Output |
|-------|-------|------|--------|
| intake | haiku | tách nguồn, gắn S-xxx | `sources.md` |
| extractor | sonnet | actor/rule/NFR/xung đột | `model.yaml` |
| gap-hunter | opus | mâu thuẫn/mơ hồ/thiếu → câu hỏi | `questions.md` |
| decomposer | sonnet | epic/feature/FR | `backlog.yaml` |
| fr-writer | sonnet | viết 1 FR theo template | `fr/FR-xxx.md` |
| critic | opus | chấm rubric, bắt bịa | `review.md` |
| consistency | opus | kiểm chéo toàn bộ | `consistency.md` |
| exporter | haiku | xuất CSV | `export/` |

Kiểm tra **tất định** (không dùng LLM) bằng `scripts/validate_fr.py`, chạy tự động qua hook mỗi khi ghi file `runs/*/fr/FR-*.md`.

## Bắt đầu nhanh

Yêu cầu: Claude Code đã cài và đăng nhập (`claude` → `/login`, chọn tài khoản subscription), Python 3.9+ (chỉ stdlib).

```bash
cd agents
claude
```
Trong Claude Code:
```
/ba-run refund-case1 inputs/case1-email       # → dừng ở CHECKPOINT 1
# Mở runs/refund-case1/questions.md, tạo runs/refund-case1/answers.md:
#   A-001: OK
#   A-002: 3.000.000đ ...
/ba-decompose refund-case1                    # → dừng ở CHECKPOINT 2, bạn duyệt backlog.yaml
/ba-write refund-case1                        # viết + review + sửa + consistency
/ba-export refund-case1                       # → runs/refund-case1/export/jira.csv
```

Kiểm tra thủ công bất cứ lúc nào:
```bash
python scripts/validate_fr.py runs/refund-case1 --all
```

Chạy không tương tác (batch), ví dụ bước đầu: `claude -p "/ba-run refund-case1 inputs/case1-email"`.
> Lưu ý: hãy kiểm tra điều khoản hiện hành của gói subscription về dùng chế độ headless/tự động hóa trước khi triển khai cho cả nhóm.

## Cấu trúc

```
CLAUDE.md                  ngữ cảnh dự án + quy tắc bất biến (SỬA cho dự án của bạn)
.claude/agents/            8 subagent
.claude/commands/          /ba-run /ba-decompose /ba-write /ba-review /ba-export
.claude/skills/fr-standard/ template, rubric, glossary, ví dụ tốt/xấu
.claude/settings.json      hook validate
scripts/                   validate_fr.py, export_jira.py
inputs/                    4 case thô tăng độ khó
evals/                     đáp án chuẩn + cách chấm
runs/                      kết quả từng lần chạy (tự sinh)
```

## Case thực hành

| Case | Độ khó | Điểm học |
|------|--------|----------|
| case1-email | thấp | thiếu thông tin, từ mơ hồ |
| case2-meeting | trung bình | mâu thuẫn giữa người tham dự (7 vs 14 ngày; 3 vs 5 triệu) |
| case3-mixed | trung bình | nhiều định dạng, bảng quy tắc, "chờ xác nhận" |
| case4-traps | cao | giải pháp lẫn yêu cầu, NFR không đo được, mâu thuẫn pháp lý |

## Tùy biến cho dự án của bạn
1. Sửa phần "Cấu hình dự án" trong `CLAUDE.md` và `glossary.md`.
2. Chỉnh `template.md` và `rubric.md` theo chuẩn tổ chức; cập nhật `SECTIONS` trong `validate_fr.py` nếu đổi tiêu đề.
3. Thay `inputs/` bằng tài liệu thật (đã ẩn danh dữ liệu nhạy cảm).
4. Tạo gold và `expected-gaps.md` cho case của bạn rồi đo (xem `evals/README.md`).

## Lưu ý quota (subscription)
Quota dùng chung giữa chat và Claude Code theo cửa sổ thời gian. Pipeline đã giảm tiêu hao bằng: model nhẹ cho việc cơ học, truyền dữ liệu qua file cô đọng, chạy lại từ bước lỗi, lô FR ≤ 4 song song. Nếu hết quota giữa chừng, chạy lại `/ba-run` hoặc `/ba-write`: lệnh sẽ tiếp tục từ file còn thiếu.
