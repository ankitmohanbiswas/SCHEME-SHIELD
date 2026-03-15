def chunk_texts(text,size=300):
    l=text.length()
    a=text.split()
    chunks=[]
    for i in range(0,l,size):
        chunk="".join(a[i:i+size])
        chunks.append(chunk)
    return chunks

