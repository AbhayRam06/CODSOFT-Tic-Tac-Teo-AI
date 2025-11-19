import streamlit as st
from main import TicTacToe

# Initialize the game
if 'game' not in st.session_state:
    st.session_state.game = TicTacToe()
    st.session_state.game_over = False
    st.session_state.winner = None

game = st.session_state.game

st.title("Tic-Tac-Toe AI")

# Custom CSS for button styling to resemble Tic-Tac-Toe board
st.markdown("""
<style>
.stButton button {
    width: 120px !important;
    height: 120px !important;
    font-size: 48px !important;
    font-weight: bold !important;
    border: 3px solid #000 !important;
    background-color: #fff !important;
    color: #000 !important;
    margin: 5px !important;
    border-radius: 0 !important;
    transition: background-color 0.3s !important;
}
.stButton button:hover {
    background-color: #f0f0f0 !important;
}
.stButton button:disabled {
    background-color: #ddd !important;
    color: #666 !important;
    cursor: not-allowed !important;
}
.board-row {
    display: flex;
    justify-content: center;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# Display the board as a grid of buttons
st.write("### Current Board:")
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        cell_content = game.board[i][j] if game.board[i][j] != ' ' else ' '
        disabled = st.session_state.game_over or game.board[i][j] != ' '
        button_key = f"{i}-{j}"
        if cols[j].button(cell_content, key=button_key, disabled=disabled, help="Click to make your move"):
            if not st.session_state.game_over and game.board[i][j] == ' ':
                game.make_move(i, j, 'X')
                winner = game.check_winner()
                if winner:
                    st.session_state.game_over = True
                    st.session_state.winner = winner
                elif game.is_full():
                    st.session_state.game_over = True
                    st.session_state.winner = 'Draw'
                else:
                    # AI move
                    ai_move = game.get_best_move()
                    if ai_move:
                        game.make_move(ai_move[0], ai_move[1], 'O')
                        winner = game.check_winner()
                        if winner:
                            st.session_state.game_over = True
                            st.session_state.winner = winner
                        elif game.is_full():
                            st.session_state.game_over = True
                            st.session_state.winner = 'Draw'
                st.rerun()

# Display game status
if st.session_state.game_over:
    if st.session_state.winner == 'Draw':
        st.success("It's a draw!")
    else:
        st.success(f"{st.session_state.winner} wins!")
else:
    st.info("Your turn (X)")

# Reset button
if st.button("🔄 Reset Game"):
    st.session_state.game = TicTacToe()
    st.session_state.game_over = False
    st.session_state.winner = None
    st.rerun()
