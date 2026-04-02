def read_and_write():
    
    with open('ds.csv', 'r') as file_in:
        content = file_in.read()
   
    res = content.replace('",', '"\t').replace(',"', '\t"')
    with open('ds.tsv', 'w') as file_out:
        file_out.write(res)
if __name__ == '__main__':
    read_and_write()   