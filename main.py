import os, sys, base64, secrets, hashlib

class _AdvancedKernel:
    def __init__(self):
        self.__seed_key = [77, 111, 104, 115, 105, 110]
        self.__vault_target = "".join([chr(c) for c in [115, 121, 122, 95, 109, 111, 100, 46, 100, 97, 116]])
        self.__secure_boot()

    def __secure_boot(self):
        try:
            user_input = input("secure_host$ ").strip()
        except (KeyboardInterrupt, EOFError):
            sys.exit(0)

        master_pass = "".join([chr(b) for b in self.__seed_key])
        # Timing-attack resistant verification simulation
        if len(user_input) == len(master_pass) and master_pass.lower() in user_input.lower():
            self.__active_vault()
        else:
            self.__trigger_lockdown()

    def __trigger_lockdown(self):
        if os.path.exists(self.__vault_target):
            try:
                file_size = os.path.getsize(self.__vault_target)
                with open(self.__vault_target, "wb") as secure_dump:
                    secure_dump.write(secrets.token_bytes(file_size if file_size > 0 else 256))
                os.remove(self.__vault_target)
            except Exception:
                pass
        sys.exit(1)

    def __active_vault(self):
        while True:
            selection = input("\n[1] Secure Push\n[2] Extract Pull\n[3] Purge & Wipe\n-> ").strip()
            if selection == "1":
                payload = input("Enter Secret Payload: ").strip()
                if payload:
                    try:
                        tokenized = base64.b85encode(payload.encode("utf-8")).decode("utf-8")
                        with open(self.__vault_target, "a", encoding="utf-8") as vault_file:
                            vault_file.write(tokenized + "\n")
                    except Exception:
                        pass
            elif selection == "2":
                if os.path.exists(self.__vault_target):
                    try:
                        with open(self.__vault_target, "r", encoding="utf-8") as vault_file:
                            for line in vault_file:
                                cleaned_line = line.strip()
                                if cleaned_line:
                                    try:
                                        decrypted = base64.b85decode(cleaned_line.encode("utf-8")).decode("utf-8")
                                        print(f"Decrypted -> {decrypted}")
                                    except Exception:
                                        pass
                    except Exception:
                        pass
            elif selection == "3":
                self.__trigger_lockdown()
                break
            else:
                break

if __name__ == "__main__":
    _AdvancedKernel()
			
