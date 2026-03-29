import sys
from collections import deque
# /*
# ** Created by Peter Krumins (peter@catonmat.net, @pkrumins on twitter)
# ** www.catonmat.net -- good coders code, great coders reuse
# **
# ** Turing Machine simulator for the Busy Beaver problem.
# ** More info at: www.catonmat.net/blog/busy-beaver
# **
# */
# rewritten in Python by Mullen Char 
#
class TuringMachine:
    def __init__(self, program, start_state='a', halt_state='h', init_symbol='0'):
        self.tape = deque([init_symbol])
        self.program = program
        self.state = start_state
        self.halt = halt_state
        self.init = init_symbol
        self.pos = 0
        self.moves = 0
        self.tape_changed = True

    def run(self, verbose=False):
        while self.state != self.halt:
            if verbose and self.tape_changed:
                self.print_tape()

            current_symbol = self.tape[self.pos]
            lhs = self.state + current_symbol

            if lhs not in self.program:
                raise ValueError(f"未知的状态组合: {lhs}")
            
            rhs = self.program[lhs]
            new_state = rhs[0]
            new_symbol = rhs[1]
            move_dir = rhs[2]

            # 更新纸带
            if current_symbol != new_symbol:
                self.tape[self.pos] = new_symbol
                self.tape_changed = True
            else:
                self.tape_changed = False

            # 更新状态
            self.state = new_state

            # 移动磁头
            if move_dir == 'l':
                self.pos -= 1
            elif move_dir == 'r':
                self.pos += 1
            else:
                raise ValueError(f"未知的移动方向: {move_dir}")

            # 处理越界（动态扩容纸带）
            if self.pos < 0:
                self.tape.appendleft(self.init)
                self.pos = 0  # 头部插入后，当前位置归零
            elif self.pos >= len(self.tape):
                self.tape.append(self.init)

            self.moves += 1

        if verbose:
            self.print_tape()

    def print_tape(self):
        print("".join(self.tape))

    def get_score(self):
        # 计算纸带上 '1'
        return sum(1 for symbol in self.tape if symbol == '1')

busy_beavers = {
    1: {
        'a0': 'h1r'
    },
    2: {
        'a0': 'b1r', 'b0': 'a1l',
        'a1': 'b1l', 'b1': 'h1r'
    },
    3: {
        'a0': 'b1r', 'b0': 'c0r', 'c0': 'c1l',
        'a1': 'h1r', 'b1': 'b1r', 'c1': 'a1l'
    },
    4: {
        'a0': 'b1r', 'b0': 'a1l', 'c0': 'h1r', 'd0': 'd1r',
        'a1': 'b1l', 'b1': 'c0l', 'c1': 'd1l', 'd1': 'a0r'
    },
    5: {
        'a0': 'b1l', 'b0': 'c1r', 'c0': 'a1l', 'd0': 'a1l', 'e0': 'h1r',
        'a1': 'a1l', 'b1': 'b1r', 'c1': 'd1r', 'd1': 'e1r', 'e1': 'c0r'
    },
    6: {
        'a0': 'b1r', 'b0': 'c1l', 'c0': 'd1l', 'd0': 'e1l', 'e0': 'a1l', 'f0': 'e1l',
        'a1': 'e0l', 'b1': 'a0r', 'c1': 'c0r', 'd1': 'f0l', 'e1': 'c1l', 'f1': 'h1r'
    }
}

def main():

    while True:
        user_input = input("请输入你想运行的 Busy Beaver 阶数 (1-5): ").strip()
        
        if user_input.lower() == 'exit':
            print("退出程序。")
            break
            
        try:
            n = int(user_input)
            if not 1 <= n <= 5:
                print("提示：阶数必须在 1 到 5之间！\n")
                continue
                
            print(f"\n[+] 正在初始化 {n} 阶 Busy Beaver...")
            tm = TuringMachine(busy_beavers[n])
            
            # 根据阶数决定是否打印每一步（防止高阶卡死终端）
            verbose_mode = True if n <= 4 else False
            if not verbose_mode:
                print("[!] 5状态步数极大，为保证性能，将关闭过程渲染，只输出最终结果。计算中...")
            else:
                print("--- 纸带演化过程 ---")

            tm.run(verbose=verbose_mode)
            
            print("--- 运行完毕 ---")
            print(f"总计步数 (Moves): {tm.moves}")
            print(f"纸带上 '1' 的数量 (Score): {tm.get_score()}\n")
            
        except ValueError:
            print("提示：输入无效，请输入 1-5 的数字。\n")

if __name__ == "__main__":
    main()