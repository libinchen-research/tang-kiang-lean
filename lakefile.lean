import Lake
open Lake DSL

package tangkiang

-- 编译验证时使用的是同一提交的本地副本（tag v4.15.0, 9837ca9d）
require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.15.0"

@[default_target]
lean_lib TangKiang
