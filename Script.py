import pandas as pd
import json

def excel_to_custom_json(excel_file_path, output_json_path, blank_line_interval=5):
    try:
        print(f"Reading data from {excel_file_path}...")
        df_player = pd.read_excel(excel_file_path, sheet_name='PlayerNameList')
        df_team = pd.read_excel(excel_file_path, sheet_name='TeamRegionList')

        df_player = df_player.fillna("")
        df_team = df_team.fillna("")
        df_player['TeamID'] = range(1, len(df_player) + 1)
        # for i in range(len(df_team)):
        #     df_team.at[i,'TeamID']=i+1
            

        players = df_player.to_dict(orient='records')
        teams = df_team.to_dict(orient='records')

        json_str = "{\n  \"PlayerNameList\": [\n"
        
        for i, player in enumerate(players):
            player_str = json.dumps(player)
            if i < len(players) - 1:
                json_str += f"  {player_str},\n"
            else:
                json_str += f"  {player_str}\n"

            if (i + 1) % blank_line_interval == 0 and i < len(players) - 1:
                json_str += "\n"
                
        json_str += "  ],\n  \"TeamRegionList\": [\n"
        
        for i, team in enumerate(teams):
            team_str = json.dumps(team)
            if i < len(teams) - 1:
                json_str += f"  {team_str},\n"
            else:
                json_str += f"  {team_str}\n"
        json_str += "  ]\n}"


        with open(output_json_path, 'w', encoding='utf-8') as f:
            f.write(json_str)
        print(f"Success! '{output_json_path}' successfully generated with a blank line every {blank_line_interval} lines.")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    INPUT_EXCEL_FILE = "Demo.xlsx" 
    INTERVAL = 5 #If team have 5 player then it will add blank line after 5 player
    excel_to_custom_json(
        excel_file_path=INPUT_EXCEL_FILE, 
        output_json_path="PlayerNameOverwrite.json", 
        blank_line_interval=INTERVAL
    )