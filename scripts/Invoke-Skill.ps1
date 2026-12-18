<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-energy-audit-factory-saving.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-energy-audit-factory-saving'
)

$ErrorActionPreference = 'Stop'
$SkillId = '297'
$SkillSlug = 'mfg-energy-audit-factory-saving'
$RepoUrl = 'https://github.com/vbc-official/mfg-energy-audit-factory-saving.git'

$RequiredInputs = @(
    @{ Field = 'Hóa đơn năng lượng 12 tháng gần nhất'; Detail = 'Hóa đơn tiền điện (theo 3 khung giờ: cao điểm, bình thường, thấp điểm, công suất phản kháng), lượng dầu/than/biomass/gas và nước.' },
    @{ Field = 'Dữ liệu sản lượng tương ứng 12 tháng'; Detail = 'Tổng sản lượng sản xuất hằng tháng để tính suất tiêu hao năng lượng trên 1 đơn vị sản phẩm (SEC).' },
    @{ Field = 'Danh mục thiết bị tiêu thụ năng lượng lớn'; Detail = 'Máy nén khí, chiller/điều hòa trung tâm, lò hơi, lò nung, hệ thống bơm quạt công suất lớn và chiếu sáng xưởng.' },
    @{ Field = 'Lịch vận hành và sơ đồ hệ thống'; Detail = 'Số ca làm việc/ngày, sơ đồ tuyến ống khí nén/hơi nước và thông số công suất lắp đặt trạm biến áp.' }
)
$Checklist = @(
    'Báo cáo phân tích cơ cấu tiêu thụ năng lượng 12 tháng và biểu đồ Suất tiêu hao năng lượng (SEC).',
    'Danh sách điểm rò rỉ khí nén, điểm mất nhiệt và thiết bị chạy không tải ghi nhận tại hiện trường.',
    'Bảng đề xuất giải pháp tiết kiệm năng lượng kèm tính toán kWh tiết kiệm, giảm phát thải CO2 và thời gian hoàn vốn (ROI).',
    'Kế hoạch hành động quản lý năng lượng (EnMS Action Plan) và quy định tắt thiết bị giờ nghỉ.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm toán năng lượng nhà máy và giải pháp tiết kiệm điện, khí nén'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
