class Solution:

    def encode(self, strs: List[str]) -> str:

        crypt = []
        for s in strs:
            for ch in s:
                key = str(ord(ch))
                while len(key) < 3:
                    key = '0' + key
                crypt.append(key)
            crypt.append('000')
        encode = "".join(crypt)
        return encode 

    def decode(self, s: str) -> List[str]:
        dec = []
        prev = 0
        for i , ch in enumerate(s):
            if( (i+1) % 3 == 0):
                decrypt = int(s[prev:i+1])
                prev = i+1
                dec.append(chr(decrypt))
        res = []
        word =""
        for ch in dec:
            if ch != '\x00':
                word += ch
            
            else:
                res.append(word)
                word = ""
        
        return res
    
        
