class Solution:
    def toHex(self, num: int) -> str:
        zero = True
        tmp = [0]*8
        p = 7
        c = 0
        nap = {
            0:'0',
            1:'1',
            2:'2',
            3:'3',
            4:'4',
            5:'5',
            6:'6',
            7:'7',
            8:'8',
            9:'9',
            10:'a',
            11:'b',
            12:'c',
            13:'d',
            14:'e',
            15:'f'}
        while num and p >= 0:
            tmp[p] += (num & 1) << c
            c += 1
            if c == 4:
                p -= 1
                c = 0
            num >>= 1
        res = []
        for n in tmp:
            if n != 0:
                zero = False
            res.append(nap[n])
        return '0' if zero else ''.join(res).lstrip('0')
