from DB.postgres import  execute_query

def get_scheme_by_name(name):
    query="""
        SELECT * FROM schemes WHERE LOWER(name) LIKE LOWER(%s);
            """
    result=execute_query(query=query,params=(f"%{name}%",),fetch=True)
    if result:
        return result[0]
    return None

def get_req_docs(scheme_id:int):
    query="""
          SELECT doc_name FROM req_documents WHERE scheme_id= %s;
            """
    result=execute_query(query=query,params=(scheme_id,),fetch=True)
    if result:
        return [row["doc_name"] for row in result]
    return []