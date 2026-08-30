import os, sys, time, base64, hashlib, secrets

class _SysManager:
    def __init__(self):
        self._m = [77, 111, 104, 115, 105, 110]
        self._d = [
            bytes([115, 121, 115]).decode(),
            bytes([95, 114, 101, 103]).decode(),
            bytes([46, 100, 97, 116]).decode()
        ]
        self._l = bytes([97, 117, 100, 105, 116, 95, 108, 111, 103, 46, 98, 105, 110]).decode()
        self._n = 16
        self._fabricate()

    def _assemble(self):
        return "".join([chr(x) for x in self._m])

    def _fabricate(self):
        for i in range(self._n):
            p = f"._nx_{i}.tmp"
            if not os.path.exists(p):
                try:
                    with open(p, "wb") as f:
                        f.write(secrets.token_bytes(64))
                except:
                    pass
        self._gate()

    def _gate(self):
        try:
            c = input("root@sys:~# ").strip()
        except:
            sys.exit(0)
            
        if self._assemble().lower() in c.lower():
            self._core()
        else:
            self._purge()
            sys.exit(1)

    def _purge(self):
        v = "".join(self._d)
        for t in [v, self._l]:
            if os.path.exists(t):
                try:
                    with open(t, "wb") as f:
                        f.write(secrets.token_bytes(256))
                    os.remove(t)
                except:
                    pass
        for i in range(self._n):
            p = f"._nx_{i}.tmp"
            if os.path.exists(p):
                try:
                    os.remove(p)
                except:
                    pass

    def _core(self):
        v = "".join(self._d)
        while True:
            x = input("\n1.W 2.R 3.X\n> ").strip()
            if x == "1":
                dt = input("Data: ").strip()
                if dt:
                    try:
                        with open(v, "a", encoding="utf-8") as f:
                            f.write(base64.b64encode(dt.encode("utf-8")).decode("utf-8") + "\n")
                    except:
                        pass
            elif x == "2":
                if os.path.exists(v):
                    try:
                        with open(v, "r", encoding="utf-8") as f:
                            for ln in f:
                                try:
                                    print("->", base64.b64decode(ln.strip().encode("utf-8")).decode("utf-8"))
                                except:
                                    pass
                    except:
                        pass
            elif x == "3":
                self._purge()
                break

if __name__ == "__main__":
    _SysManager()
      
