import pandas as pd

제품별 분석 ={
    'A':{},
    'B':{},
    'C':{},
    'D': {}
}





if __name__ == "__main__":
    sales = pd.read_csv('./data/new_sales.csv').to_dict("records")

    unique_products = []
    for sale in sales:
        unique_products.append(sale["제품명"])
    unique_products = list(set(unique_products))
    print(unique_products)


    exit()
    unique_products = []
    for sale in sales:
            if sale["product"] not in unique_products:
                    uniquse_products.append(sale["product"])
