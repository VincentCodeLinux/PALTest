video_game_list = []
while True:
    quit_input = input("Do you wish to quit? (y/n):")
    if quit_input == "y":
        top_sold_game = max(video_game_list, key=lambda check: check["Price"] * check["Copies"] )
        total_revenue_game = top_sold_game["Price"] * top_sold_game["Copies"]
        print(f"The highest sold game is {top_sold_game["GameName"]} with a total revenue of ${total_revenue_game:.2f}")
        break
    else:
        game_input = input("Enter the name of the game:")
        price_input = float(input("Enter the price of the game:"))
        copies_input = int(input("Enter the number of copies the game sold:"))
        all_info_directed = {
            "GameName" : game_input,
            "Price" : price_input,
            "Copies" : copies_input
        }
        video_game_list.append(all_info_directed)
