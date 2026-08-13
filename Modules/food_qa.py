import pandas as pd


data = pd.read_csv(
    "Knowledge_Base/food_knowledge.csv"
)


def food_answer(question):

    question = question.lower()


    # Search food name
    for index, row in data.iterrows():

        food = row["Food_Name"].lower()

        if food in question:

            return (
                f"{row['Food_Name']} is a "
                f"{row['Cuisine']} food. "
                f"It belongs to {row['Category']} category. "
                f"It tastes {row['Taste']} "
                f"and is best for {row['Best_For']}."
            )


    # Vegetarian recommendation
    if "vegetarian" in question:

        foods = data[data["Vegetarian"] == "Yes"]

        return (
            "Vegetarian options are: "
            + ", ".join(foods["Food_Name"])
        )


    # Spicy recommendation
    if "spicy" in question:

        foods = data[data["Spice_Level"].str.contains("High|Medium")]

        return (
            "Spicy food options are: "
            + ", ".join(foods["Food_Name"])
        )


    return "Sorry, I could not find a suitable food recommendation."