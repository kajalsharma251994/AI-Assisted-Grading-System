import pandas as pd
import os
import json


def save_history(data):

    os.makedirs("history", exist_ok=True)

    file = "history/grading_history.csv"


    if os.path.exists(file):

        df = pd.read_csv(file)

        df = pd.concat(
            [
                df,
                pd.DataFrame([data])
            ],
            ignore_index=True
        )

    else:

        df = pd.DataFrame([data])


    df.to_csv(
        file,
        index=False
    )



def save_json(data):

    os.makedirs("history", exist_ok=True)

    filename = (
        "history/"
        + data["student"]
        + ".json"
    )


    with open(filename, "w") as f:

        json.dump(
            data,
            f,
            indent=4
        )