# latest := "3"   # 每次新增时手动改这个数字
#
# default:
#     @just run-{{latest}}
#
# run num:
#     @echo "Running run-{{num}}..."
#
# run-1:
#     @python two*.py
#
# run-2:
#     @python valid*.py


default:
    @just run-latest

# 自动找到编号最大的 run-N 并执行
run-latest:
    @NUM=$(grep -oE '^run-[0-9]+:' Justfile | sed 's/run-//;s/://' | sort -n | tail -1) && just run-$NUM

# 运行指定编号
run num:
    @echo "Running run-{{num}}..."

run-1:
    @python two*.py

run-2:
    @python valid*.py

run-3:
    @python contains*.py

run-4:
    @python group*.py