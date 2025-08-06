class HashTable:
    
    def __init__(self, size=26):
        self.size = size
        self.table = [{'status': 'never used', 'key': None} for _ in range(size)]

    def set_slot_status(self, idx: int, status: str) -> None:
        self.table[idx]['status'] = status

    def set_slot_key(self, idx: int, key: str) -> None:
        self.table[idx]['key'] = key

    def get_hash_index(self, key: str) -> int:
        hash_value = key[-1]
        hash_index = ord(hash_value) - ord('a') # 'a' -> 0, 'z' -> 25 
        return hash_index

    def search(self, key: str) -> int:
        
        search_result = -1
        hash_idx = self.get_hash_index(key)
        search_sequence = [idx % self.size for idx in range(hash_idx, hash_idx + self.size)]

        for search_idx in search_sequence:
        
            table_slot = self.table[search_idx]
            slot_status = table_slot['status']
            slot_key = table_slot['key']
            if slot_status == 'never used':
                break
            elif slot_status == 'occupied' and slot_key == key:
                search_result = search_idx
                break
            else:
                continue
        
        return search_result
        
    def insertion(self, key: str) -> None:

        if self.search(key) != -1:
            return 

        hash_idx = self.get_hash_index(key)

        insert_sequence = [idx % self.size for idx in range(hash_idx, hash_idx + self.size)]

        for insert_idx in insert_sequence:
            
            table_slot = self.table[insert_idx]
            slot_status = table_slot['status']
            
            if slot_status == 'occupied':
                continue
            else:
                self.set_slot_status(insert_idx, 'occupied')
                self.set_slot_key(insert_idx, key)
                break

        return

    def deletion(self, key: str) -> None:

        delete_idx = self.search(key)

        if delete_idx != -1:
            self.set_slot_status(delete_idx, 'tombstone')
            self.set_slot_key(delete_idx, None)
        
        return

    def traversal(self) -> str:

        traversal_result = ""

        for slot in self.table:
            if slot['key'] != None:
                traversal_result += slot['key']+ " "

        traversal_result.strip()

        return traversal_result

def parse_commands(line):
    
    command_line = line.split()
    
    command_list = []

    for command in command_line:

        method = command[0]
        key = command[1:]

        command_list.append((method, key))

    return command_list

def main():
    
    hashtable = HashTable()
    
    command_list = parse_commands(input().strip())

    for (method, key) in command_list:

        if method == 'A':
            hashtable.insertion(key)

        elif method == 'D':
            hashtable.deletion(key)

    result = hashtable.traversal()

    print(result)

if __name__ == '__main__':
    main()
