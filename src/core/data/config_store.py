import sqlite3
from langchain_core.runnables import RunnableConfig

# Getting the thread_ids saved in the database
def get_all_threads():
    conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT thread_id FROM checkpoints")
    threads = cursor.fetchall()
    prev_threds: list[RunnableConfig] = []
    for thread in threads:
        print(type(thread))
        print(f"The threadid is {thread}")
        prev_threds.append({"configurable": {"thread_id": thread[0]}})

    return prev_threds


_id = 0
config_table : list[RunnableConfig] = get_all_threads() 


def get_configs(): 
    ans : list[str] = []
    for config in config_table:
        ans.append(config["configurable"]["thread_id"])
    return ans

def add_new_config():
    global _id
    print("Before increment:", _id)
    _id = _id + 1 
    new_id = str(_id)
    print(f"The new id is {new_id}")
    config: RunnableConfig = {"configurable": {"thread_id": new_id}}
    config_table.append(config)
    return config
