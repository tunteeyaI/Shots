from groq import generate_response
def main():
    print("===SHOT LEARNING===")
    while True:
        category=input("Enter a category(i.e,Subject,Fashion,etc):").strip()
        if not category:
            print("Please try again.")
            continue #ask the user to enter the category again
        elif category.lower()=='exit':
            break #stop the program
        #enter an item in the category
        item=input(f"Enter an item in the {category} category").strip()
        if not item:
            print("Please enter an item")
            continue
        elif item.lower()=='exit':
            break
        #one shot learning
        prompt=f'Answer any question about {item} in the {category} category'
        response=generate_response(prompt)
        print("\n",response,"\n")
        #one shot learning
        print("===ONE SHOT LEARNING===")
        prompt_one=f"""Answer the following questions about {item} in the {category}
        in the following format:
        Question: What is {item}?
        Answer:{item} is a type of {category}"""
        response_one=generate_response(prompt_one)
        print("\n",response_one,"\n")
        #few shot learning
        print("===FEW SHOT LEARNING===")
        prompt_few=f"""Answer the following question about{item} in the {category} in the following fromat
        Question:What is {item}?
        Answer:{item} is a type of {category}
        Question:What is an apple?
        Answer:An apple is a type of fruit"""
        response_few=generate_response(prompt_few)
        print("\n",response_few,"\n")
if __name__=="__main__":
    main()