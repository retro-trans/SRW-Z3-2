import struct,unittest
from tools import ppc_exec as P

class SignedWordDivision(unittest.TestCase):
    def run_division(self,a,b):
        mem=P.Memory();word=(31<<26)|(3<<21)|(4<<16)|(5<<11)|(491<<1)
        mem.map(0x10000,struct.pack('>I',word));vm=P.Machine(mem);vm.pc=0x10000
        vm.r[4]=a&P.M64;vm.r[5]=b&P.M64;vm.step();return P.sext(vm.r[3],64)

    def test_signed_word_quotient_truncates_towards_zero(self):
        for a,b,want in ((30000,10000,3),(99999999,10000000,9),(-7,3,-2),(7,-3,-2),(-7,-3,2),(0x100000007,3,2)):
            with self.subTest(a=a,b=b):self.assertEqual(self.run_division(a,b),want)

    def test_undefined_results_raise(self):
        for a,b in ((1,0),(-(1<<31),-1)):
            with self.subTest(a=a,b=b),self.assertRaises(P.Unsupported):self.run_division(a,b)
