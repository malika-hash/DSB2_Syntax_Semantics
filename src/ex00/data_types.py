def data_types():
    # 8 ta har xil turdagi o'zgaruvchilar
    var_int = 10                # int (butun son)
    var_str = "School 21"       # str (matn)
    var_float = 21.0            # float (o'nlik son)
    var_bool = True             # bool (mantiqiy: rost/yolg'on)
    var_list = [1, 2, 3]        # list (ro'yxat)
    var_dict = {"a": 1}         # dict (lug'at)
    var_tuple = (1, 2)          # tuple (o'zgarmas kortej)
    var_set = {1, 2, 3}         # set (to'plam)

    # Ularning turlarini (type) nomini bitta ro'yxatga yig'amiz
    res = [
        type(var_int).__name__,
        type(var_str).__name__,
        type(var_float).__name__,
        type(var_bool).__name__,
        type(var_list).__name__,
        type(var_dict).__name__,
        type(var_tuple).__name__,
        type(var_set).__name__
    ]
    
    # Natijani aynan shartda so'ralgan formatda chiqaramiz
    print(f"[{', '.join(res)}]")

if __name__ == '__main__':
    data_types()