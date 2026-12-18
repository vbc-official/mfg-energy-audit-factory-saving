#!/usr/bin/env python3
"""Python runner and input validator for mfg-energy-audit-factory-saving."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "297",
  "slug": "mfg-energy-audit-factory-saving",
  "title": "Kiểm toán năng lượng nhà máy và giải pháp tiết kiệm điện, khí nén",
  "description": "Thực hiện kiểm toán năng lượng nội bộ, phân tích cơ cấu tiêu thụ điện - khí nén - nhiệt/hơi, xác định các điểm lãng phí năng lượng lớn (rò rỉ khí nén, chạy không tải, hệ số công suất thấp) và lập danh mục giải pháp tiết kiệm có tính toán thời gian hoàn vốn (ROI).",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hóa đơn năng lượng 12 tháng gần nhất",
      "detail": "Hóa đơn tiền điện (theo 3 khung giờ: cao điểm, bình thường, thấp điểm, công suất phản kháng), lượng dầu/than/biomass/gas và nước."
    },
    {
      "field": "Dữ liệu sản lượng tương ứng 12 tháng",
      "detail": "Tổng sản lượng sản xuất hằng tháng để tính suất tiêu hao năng lượng trên 1 đơn vị sản phẩm (SEC)."
    },
    {
      "field": "Danh mục thiết bị tiêu thụ năng lượng lớn",
      "detail": "Máy nén khí, chiller/điều hòa trung tâm, lò hơi, lò nung, hệ thống bơm quạt công suất lớn và chiếu sáng xưởng."
    },
    {
      "field": "Lịch vận hành và sơ đồ hệ thống",
      "detail": "Số ca làm việc/ngày, sơ đồ tuyến ống khí nén/hơi nước và thông số công suất lắp đặt trạm biến áp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thu thập dữ liệu hóa đơn 12 tháng và tính Suất tiêu hao năng lượng (SEC)",
      "actions": [
        "Tổng hợp sản lượng kWh điện theo 3 khung giờ (Cao điểm, Bình thường, Thấp điểm), tiền phạt công suất phản kháng (Cos phi) và chi phí nhiên liệu nhiệt.",
        "Tính Suất tiêu hao năng lượng (SEC = Tổng năng lượng / Tổng sản lượng) theo từng tháng và vẽ biểu đồ tương quan để phát hiện tháng bất thường."
      ]
    },
    {
      "stepTitle": "Phân tích cân bằng năng lượng (Energy Balance) xác định phụ tải trọng điểm",
      "actions": [
        "Đo đạc hoặc ước tính tỷ trọng tiêu thụ của từng hệ thống: Động cơ sản xuất, Máy nén khí, Làm mát (HVAC/Chiller), Lò hơi/Gia nhiệt và Chiếu sáng.",
        "Xác định 20% khu vực/hệ thống tiêu thụ 80% năng lượng (SEU - Significant Energy Uses) để tập trung kiểm toán sâu."
      ]
    },
    {
      "stepTitle": "Khảo sát hiện trường phát hiện lãng phí (Energy Walk-through Audit)",
      "actions": [
        "Hệ thống Khí nén: Kiểm tra rò rỉ tại các khớp nối/van bằng thiết bị siêu âm hoặc nước xà phòng vào giờ nghỉ trưa; kiểm tra áp suất cài đặt có bị dư thừa không.",
        "Hệ thống Điện & Chiếu sáng: Kiểm tra thiết bị chạy không tải giờ nghỉ, hệ số Cos phi tại tủ tụ bù, lọc gió điều hòa bẩn, và khả năng thay đèn cũ sang LED/lắp biến tần (VFD) cho bơm quạt."
      ]
    },
    {
      "stepTitle": "Đánh giá hệ thống Nhiệt/Hơi và Lịch vận hành khung giờ cao điểm",
      "actions": [
        "Kiểm tra bảo ôn đường ống hơi/nước nóng bị rách hở, bẫy hơi (Steam Trap) bị kẹt xì và nhiệt độ khói thải lò hơi.",
        "Rà soát khả năng chuyển dịch các công đoạn tiêu thụ điện lớn (nghiền, trộn, nén khí tích trữ) ra khỏi khung giờ cao điểm."
      ]
    },
    {
      "stepTitle": "Lập danh mục giải pháp tiết kiệm năng lượng kèm tính toán Payback / ROI",
      "actions": [
        "Phân nhóm giải pháp: (1) Không tốn chi phí/Chi phí thấp (sửa rò rỉ khí nén, tắt máy giờ nghỉ, hạ áp suất nén, vệ sinh tản nhiệt) và (2) Cần đầu tư (biến tần VFD, đèn LED, thu hồi nhiệt, điện mặt trời áp mái).",
        "Tính chi phí đầu tư, sản lượng kWh/nhiên liệu tiết kiệm hằng năm, tiền tiết kiệm và Thời gian hoàn vốn (Simple Payback) để trình duyệt."
      ]
    }
  ],
  "rules": [
    "Suất tiêu hao năng lượng (SEC - Specific Energy Consumption) = Tổng năng lượng tiêu thụ (kWh hoặc MJ) / Tổng sản lượng sản phẩm.",
    "Thời gian hoàn vốn đơn giản (Simple Payback - năm) = Chi phí đầu tư ban đầu / Số tiền tiết kiệm ròng mỗi năm.",
    "Quy tắc khí nén: Giảm áp suất cài đặt máy nén khí xuống 1 bar giúp tiết kiệm khoảng 6-8% điện năng tiêu thụ của máy nén; một lỗ rò 3mm ở 7 bar có thể gây lãng phí hàng chục triệu đồng tiền điện mỗi năm."
  ],
  "pitfalls": [
    "Cài đặt áp suất máy nén khí quá cao (ví dụ 8-9 bar) trong khi máy sản xuất chỉ cần 6 bar, hoặc dùng khí nén áp suất cao để thổi bụi vệ sinh xưởng.",
    "Bỏ qua việc bảo trì tủ tụ bù khiến hệ số công suất Cos phi xuống dưới 0.90, phải đóng tiền phạt công suất phản kháng hằng tháng.",
    "Đo lượng điện tiêu thụ tổng của cả nhà máy mà không lắp đồng hồ đo nhánh (Sub-metering) cho các xưởng/máy lớn nên không biết khu vực nào đang lãng phí."
  ],
  "checklist": [
    "Báo cáo phân tích cơ cấu tiêu thụ năng lượng 12 tháng và biểu đồ Suất tiêu hao năng lượng (SEC).",
    "Danh sách điểm rò rỉ khí nén, điểm mất nhiệt và thiết bị chạy không tải ghi nhận tại hiện trường.",
    "Bảng đề xuất giải pháp tiết kiệm năng lượng kèm tính toán kWh tiết kiệm, giảm phát thải CO2 và thời gian hoàn vốn (ROI).",
    "Kế hoạch hành động quản lý năng lượng (EnMS Action Plan) và quy định tắt thiết bị giờ nghỉ."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
