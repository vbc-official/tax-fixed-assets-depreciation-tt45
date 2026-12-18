<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-fixed-assets-depreciation-tt45.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-fixed-assets-depreciation-tt45'
)

$ErrorActionPreference = 'Stop'
$SkillId = '048'
$SkillSlug = 'tax-fixed-assets-depreciation-tt45'
$RepoUrl = 'https://github.com/vbc-official/tax-fixed-assets-depreciation-tt45.git'

$RequiredInputs = @(
    @{ Field = 'Hồ sơ hình thành TSCĐ'; Detail = 'Hóa đơn GTGT, hợp đồng mua bán, biên bản bàn giao nghiệm thu, chứng từ thanh toán >= 5 triệu không dùng tiền mặt, lệ phí trước bạ (nếu có).' },
    @{ Field = 'Bảng tính khấu hao kỳ trước'; Detail = 'Nguyên giá, giá trị hao mòn lũy kế, giá trị còn lại và thời gian khấu hao còn lại của từng mã tài sản.' },
    @{ Field = 'Thông báo phương pháp khấu hao'; Detail = 'Văn bản đăng ký phương pháp trích khấu hao đã gửi cơ quan thuế.' },
    @{ Field = 'Biên bản kiểm kê & thanh lý'; Detail = 'Hồ sơ đánh giá hiện trạng TSCĐ đang sử dụng, tạm ngừng hoạt động hoặc thanh lý trong kỳ.' }
)
$Checklist = @(
    'Thẻ TSCĐ và Sổ theo dõi TSCĐ chi tiết từng mã tài sản.',
    'Bảng tính phân bổ khấu hao hàng tháng/năm khớp 100% với TK 211, 213, 214.',
    'Bảng theo dõi phần khấu hao không được trừ (xe <= 9 chỗ > 1,6 tỷ, tài sản tạm ngừng).',
    'Hồ sơ thanh lý/nhượng bán TSCĐ (Quyết định, Biên bản, HĐĐT, bút toán 711/811).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quản lý Tài sản cố định và kiểm soát khung khấu hao hợp lệ thuế'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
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
