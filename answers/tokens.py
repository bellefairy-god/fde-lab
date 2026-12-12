def pairs(text):
    result = []
    for i in range(len(text) - 1):
        result.append(text[i:i+2])
    return result

if __name__ == "__main__":
    print(pairs("上海住宿"))
    print(pairs("上海出差住宿"))
    print(pairs("住"))
