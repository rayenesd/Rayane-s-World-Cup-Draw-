import streamlit as st
import random
import pandas as pd

# -------------------------
# Page Config & Title
# -------------------------
st.set_page_config(page_title="World Cup Simulator", layout="wide")
st.title("Welcome to Rayane's World Cup Draw🏆")

# -------------------------
# Sidebar Navigation
# -------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Draw", "Group Phase", "Knockout Phase"])

# -------------------------
# Data & Flags
# -------------------------
flags = {
    "Spain": "🇪🇸", "Argentina": "🇦🇷", "France": "🇫🇷", "England": "🏴󠁧󠁢󠁥󠁮󠁧󠁿", "Brazil": "🇧🇷", 
    "Portugal": "🇵🇹", "Netherlands": "🇳🇱", "Belgium": "🇧🇪", "Germany": "🇩🇪",
    "Croatia": "🇭🇷", "Morocco": "🇲🇦", "Colombia": "🇨🇴", "Uruguay": "🇺🇾", "Switzerland": "🇨🇭", 
    "Japan": "🇯🇵", "Senegal": "🇸🇳", "Iran": "🇮🇷", "Korea Republic": "🇰🇷", "Ecuador": "🇪🇨", 
    "Austria": "🇦🇹", "Australia": "🇦🇺",
    "Norway": "🇳🇴", "Panama": "🇵🇦", "Egypt": "🇪🇬", "Algeria": "🇩🇿", "Scotland": "🏴󠁧󠁢󠁳󠁣󠁴󠁿", 
    "Paraguay": "🇵🇾", "Tunisia": "🇹🇳", "Côte d’Ivoire": "🇨🇮", "Uzbekistan": "🇺🇿", 
    "Qatar": "🇶🇦", "Saudi Arabia": "🇸🇦", "South Africa": "🇿🇦",
    "Jordan": "🇯🇴", "Cabo Verde": "🇨🇻", "Ghana": "🇬🇭", "Curaçao": "🇨🇼", "Haiti": "🇭🇹", 
    "New Zealand": "🇳🇿",
    "Mexico": "🇲🇽", "Canada": "🇨🇦", "USA": "🇺🇸",
    "UEFA play-off A": "🇪🇺", "UEFA play-off B": "🇪🇺", "UEFA play-off C": "🇪🇺", "UEFA play-off D": "🇪🇺",
    "FIFA Play-Off 1": "🏳️", "FIFA Play-Off 2": "🏳️"
}

def get_name_with_flag(name):
    return f"{flags.get(name, '🏳️')} {name}"

pot_1 = ["Spain", "Argentina", "France", "England", "Brazil", "Portugal", "Netherlands", "Belgium", "Germany"]
pot_2 = ["Croatia", "Morocco", "Colombia", "Uruguay", "Switzerland", "Japan", "Senegal", "Iran",
         "Korea Republic", "Ecuador", "Austria", "Australia"]
pot_3 = ["Norway", "Panama", "Egypt", "Algeria", "Scotland", "Paraguay", "Tunisia", "Côte d’Ivoire",
         "Uzbekistan", "Qatar", "Saudi Arabia", "South Africa"]
pot_4 = ["Jordan", "Cabo Verde", "Ghana", "Curaçao", "Haiti", "New Zealand",
         "UEFA play-off A", "UEFA play-off B", "UEFA play-off C", "UEFA play-off D",
         "FIFA Play-Off 1", "FIFA Play-Off 2"]

# -------------------------
# Initialize Session State
# -------------------------
if "all_groups" not in st.session_state:
    st.session_state.all_groups = [[] for _ in range(12)]
if "ranking_data" not in st.session_state:
    st.session_state.ranking_data = {}
if "knockout_teams" not in st.session_state:
    st.session_state.knockout_teams = []
if "match_results" not in st.session_state:
    st.session_state.match_results = {}
if "draw_done" not in st.session_state:
    st.session_state.draw_done = False

scores = [0, 1, 2, 3, 4, 5]

# ==============================================================================
# PAGE 1: DRAW
# ==============================================================================
if page == "Draw":
    st.header("1. Group Stage Draw")
    
    # Center the button
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        draw_btn = st.button("Draw", use_container_width=True)
    
    if draw_btn:
        # Reset
        st.session_state.all_groups = [["Mexico"], ["Canada"], [], ["USA"], [], [], [], [], [], [], [], []]
        st.session_state.ranking_data = {}
        st.session_state.knockout_teams = []
        st.session_state.match_results = {}
        
        current_pots = [pot_1.copy(), pot_2.copy(), pot_3.copy(), pot_4.copy()]

        # Fill seeded groups (A, B, D)
        seeded_indices = [0, 1, 3]
        for idx in seeded_indices:
            group = st.session_state.all_groups[idx]
            for pot in current_pots[1:]: 
                team = random.choice(pot)
                group.append(team)
                pot.remove(team)

        # Fill others
        other_indices = [2, 4, 5, 6, 7, 8, 9, 10, 11]
        for idx in other_indices:
            group = st.session_state.all_groups[idx]
            for pot in current_pots:
                team = random.choice(pot)
                group.append(team)
                pot.remove(team)

        st.session_state.draw_done = True
        st.success("Draw Complete!")

    # ONLY Show Groups if draw is done
    if st.session_state.draw_done:
        for i in range(0, 12, 4): 
            cols = st.columns(4)
            for j, col in enumerate(cols):
                if i + j < 12:
                    group_letter = chr(65 + i + j)
                    col.markdown(f"#### Group {group_letter}")
                    for team in st.session_state.all_groups[i + j]:
                        col.write(get_name_with_flag(team))
                    col.markdown("---")
    else:
        st.info("Click 'Perform Draw' to reveal the groups.")

# ==============================================================================
# PAGE 2: GROUP PHASE
# ==============================================================================
elif page == "Group Phase":
    st.header("2. Group Stage Matches & Standings")

    if not st.session_state.draw_done:
        st.warning("⚠️ Please go to the 'Draw' page first!")
    else:
        # Center the button
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            sim_clicked = st.button("Simulate All Matches", use_container_width=True)
        
        if sim_clicked:
            st.session_state.ranking_data = {}
            st.session_state.match_results = {} 
            
            for g_index, group in enumerate(st.session_state.all_groups):
                g_name = f"Group {chr(65+g_index)}"
                ranking = {team: {"points":0, "gf":0, "ga":0, "gd":0} for team in group}
                matches_log = []

                schedule = [
                    ("Round 1", [(0,2), (1,3)]),
                    ("Round 2", [(0,3), (1,2)]),
                    ("Round 3", [(0,1), (2,3)])
                ]
                
                for round_name, matches in schedule:
                    round_matches = []
                    for idx1, idx2 in matches:
                        t1, t2 = group[idx1], group[idx2]
                        s1, s2 = random.choice(scores), random.choice(scores)
                        
                        # Update Ranking
                        ranking[t1]["gf"] += s1
                        ranking[t1]["ga"] += s2
                        ranking[t2]["gf"] += s2
                        ranking[t2]["ga"] += s1
                        
                        if s1 > s2:
                            ranking[t1]["points"] += 3
                        elif s2 > s1:
                            ranking[t2]["points"] += 3
                        else:
                            ranking[t1]["points"] += 1
                            ranking[t2]["points"] += 1
                            
                        ranking[t1]["gd"] = ranking[t1]["gf"] - ranking[t1]["ga"]
                        ranking[t2]["gd"] = ranking[t2]["gf"] - ranking[t2]["ga"]
                        
                        round_matches.append(f"{get_name_with_flag(t1)} **{s1} - {s2}** {get_name_with_flag(t2)}")
                    matches_log.append((round_name, round_matches))
                
                # Save data
                sorted_rank = sorted(
                    ranking.items(), 
                    key=lambda x: (x[1]["points"], x[1]["gd"], x[1]["gf"]), 
                    reverse=True
                )
                st.session_state.ranking_data[g_name] = sorted_rank
                st.session_state.match_results[g_index] = matches_log

        # Display Results
        if st.session_state.ranking_data:
            # Swapped order: Match Results first
            view_mode = st.radio("View:", ["Match Results", "Standings Table"], horizontal=True)
            
            if view_mode == "Match Results":
                for i in range(0, 12, 3): 
                    cols = st.columns(3)
                    for j in range(3):
                        if i+j < 12:
                            g_index = i+j
                            g_name = f"Group {chr(65+g_index)}"
                            results = st.session_state.match_results.get(g_index, [])
                            
                            with cols[j]:
                                st.subheader(g_name)
                                for r_name, matches in results:
                                    st.caption(f"_{r_name}_")
                                    for m in matches:
                                        st.write(m)
                                st.divider()

            elif view_mode == "Standings Table":
                for i in range(0, 12, 2): 
                    cols = st.columns(2)
                    for j in range(2):
                        if i+j < 12:
                            g_letter = chr(65+i+j)
                            g_name = f"Group {g_letter}"
                            data = st.session_state.ranking_data.get(g_name, [])
                            
                            with cols[j]:
                                st.subheader(g_name)
                                table_data = []
                                for team, stats in data:
                                    table_data.append({
                                        "Team": get_name_with_flag(team),
                                        "Points": stats['points'],
                                        "GF": stats['gf'],
                                        "GA": stats['ga'],
                                        "GD": stats['gd']
                                    })
                                df = pd.DataFrame(table_data)
                                st.dataframe(df, hide_index=True, use_container_width=True)

# ==============================================================================
# PAGE 3: KNOCKOUT PHASE
# ==============================================================================
elif page == "Knockout Phase":
    st.header("3. Knockout Stage (Round of 32)")
    
    if not st.session_state.ranking_data:
        st.warning("⚠️ You must simulate the group stage first!")
    else:
        # Center the button
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            gen_bracket = st.button("Generate Bracket", use_container_width=True)
            
        if gen_bracket:
            qualified = []
            thirds = []
            
            for g_name, ranking in st.session_state.ranking_data.items():
                qualified.append(ranking[0][0]) # 1st
                qualified.append(ranking[1][0]) # 2nd
                thirds.append((ranking[2][0], ranking[2][1])) # 3rd

            thirds.sort(key=lambda x: (x[1]['points'], x[1]['gd'], x[1]['gf']), reverse=True)
            best_8_thirds = [t[0] for t in thirds[:8]]
            qualified.extend(best_8_thirds)
            
            random.shuffle(qualified)
            st.session_state.knockout_teams = qualified
            
        if st.session_state.knockout_teams:
            current_round_teams = st.session_state.knockout_teams
            rounds = ["Round of 32", "Round of 16", "Quarter-Finals", "Semi-Finals", "Final"]
            
            for r_name in rounds:
                st.markdown(f"### {r_name}")
                next_round_teams = []
                
                # 3 columns for better spacing
                cols = st.columns(3) 
                
                for i in range(0, len(current_round_teams), 2):
                    t1 = current_round_teams[i]
                    t2 = current_round_teams[i+1]
                    
                    s1, s2 = random.choice(scores), random.choice(scores)
                    while s1 == s2: 
                        s1, s2 = random.choice(scores), random.choice(scores)
                        
                    winner = t1 if s1 > s2 else t2
                    next_round_teams.append(winner)
                    
                    col_idx = (i // 2) % 3
                    with cols[col_idx]:
                        st.write(f"{get_name_with_flag(t1)} **{s1}-{s2}** {get_name_with_flag(t2)}")
                        st.caption(f"Winner: {winner}")
                        st.divider()
                
                current_round_teams = next_round_teams
                
                if len(current_round_teams) == 1:
                    st.success(f"🏆 THE CHAMPION IS: {get_name_with_flag(current_round_teams[0])}!")
                    break