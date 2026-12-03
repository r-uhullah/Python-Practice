
import io
from datetime import datetime

import requests
import chess
import chess.pgn
import streamlit as st


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Chess Companion | Performance Lab",
    page_icon="♟",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_BASE = "https://api.chess.com/pub"
REQUEST_TIMEOUT = (5, 15)
MAX_PGN_LENGTH = 2_000_000

HEADERS = {
    "User-Agent": (
        "ChessCompanionDashboard/1.0 "
        "(Python Streamlit Chess Analysis Application)"
    ),
    "Accept": "application/json",
}

PIECE_SYMBOLS = {
    chess.Piece(chess.KING, chess.WHITE): "♔",
    chess.Piece(chess.QUEEN, chess.WHITE): "♕",
    chess.Piece(chess.ROOK, chess.WHITE): "♖",
    chess.Piece(chess.BISHOP, chess.WHITE): "♗",
    chess.Piece(chess.KNIGHT, chess.WHITE): "♘",
    chess.Piece(chess.PAWN, chess.WHITE): "♙",
    chess.Piece(chess.KING, chess.BLACK): "♚",
    chess.Piece(chess.QUEEN, chess.BLACK): "♛",
    chess.Piece(chess.ROOK, chess.BLACK): "♜",
    chess.Piece(chess.BISHOP, chess.BLACK): "♝",
    chess.Piece(chess.KNIGHT, chess.BLACK): "♞",
    chess.Piece(chess.PAWN, chess.BLACK): "♟",
}

TIME_CONTROLS = {
    "Bullet": "chess_bullet",
    "Blitz": "chess_blitz",
    "Rapid": "chess_rapid",
}

# ============================================================
# PREMIUM DARK THEME
# ============================================================

st.markdown(
    """
    <style>
    :root {
        color-scheme: dark;
    }

    .stApp {
        background: #121212;
        color: #f3f4f6;
    }

    [data-testid="stHeader"] {
        background: rgba(18, 18, 18, 0.95);
    }

    [data-testid="stSidebar"] {
        background: #191b20;
        border-right: 1px solid #30343b;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    .main .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    h1, h2, h3 {
        color: #f5f7fa !important;
        letter-spacing: -0.025em;
    }

    .hero {
        background: linear-gradient(135deg, #202a24, #191b20 65%);
        border: 1px solid #35493b;
        border-radius: 18px;
        padding: 28px 30px;
        margin-bottom: 24px;
    }

    .hero-label {
        color: #9aa5a0;
        text-transform: uppercase;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.15em;
    }

    .hero-title {
        font-size: 2.15rem;
        font-weight: 800;
        margin: 8px 0;
        color: #f5f7fa;
    }

    .hero-subtitle {
        color: #a9b3ae;
        font-size: 0.96rem;
    }

    .section-label {
        color: #a7b1ac;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.13em;
        font-weight: 700;
        margin-bottom: 12px;
    }

    [data-testid="stMetric"] {
        background: #1b1e23;
        border: 1px solid #30343b;
        border-radius: 14px;
        padding: 18px 18px 14px;
    }

    [data-testid="stMetricLabel"] {
        color: #b4bcb8 !important;
    }

    [data-testid="stMetricValue"] {
        color: #8be9a7 !important;
        font-weight: 800;
    }

    [data-testid="stMetricDelta"] {
        color: #8be9a7 !important;
    }

    div[data-baseweb="tab-list"] {
        gap: 10px;
        border-bottom: 1px solid #30343b;
    }

    button[data-baseweb="tab"] {
        background: #1b1e23;
        border-radius: 10px 10px 0 0;
        padding: 12px 18px;
        color: #b4bcb8;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background: #263b2d;
        color: #8be9a7;
    }

    div[data-testid="stAlert"] {
        border-radius: 12px;
    }

    div[data-testid="stExpander"] {
        background: #1b1e23;
        border: 1px solid #30343b;
        border-radius: 12px;
    }

    .board-caption {
        color: #a7b1ac;
        font-size: 0.88rem;
        margin-top: 8px;
    }

    .stButton > button {
        border-radius: 10px;
        border: 1px solid #405a48;
        font-weight: 600;
    }

    hr {
        border-color: #30343b;
    }

    @media (max-width: 700px) {
        .main .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero-title {
            font-size: 1.6rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HTTP AND API HELPERS
# ============================================================

class ChessAPIError(Exception):
    """An expected Chess.com API or response error."""


@st.cache_data(ttl=300, show_spinner=False)
def fetch_json(url):
    """
    Retrieve JSON from Chess.com with a timeout, explicit headers,
    response validation, and a short-lived cache.
    """
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT,
        )

        if response.status_code == 404:
            raise ChessAPIError(
                "The requested Chess.com resource was not found."
            )

        if response.status_code == 429:
            raise ChessAPIError(
                "Chess.com rate-limited the request. Please wait and retry."
            )

        if response.status_code in (401, 403):
            raise ChessAPIError(
                "Chess.com denied this request. Please try again later."
            )

        response.raise_for_status()

        try:
            payload = response.json()
        except ValueError as exc:
            raise ChessAPIError(
                "Chess.com returned an invalid JSON response."
            ) from exc

        if not isinstance(payload, dict):
            raise ChessAPIError(
                "Chess.com returned an unexpected response format."
            )

        return payload

    except ChessAPIError:
        raise

    except requests.exceptions.Timeout as exc:
        raise ChessAPIError(
            "The Chess.com server took too long to respond."
        ) from exc

    except requests.exceptions.ConnectionError as exc:
        raise ChessAPIError(
            "Could not connect to Chess.com. Check your internet connection."
        ) from exc

    except requests.exceptions.HTTPError as exc:
        raise ChessAPIError(
            f"Chess.com returned an HTTP error: {exc}"
        ) from exc

    except requests.exceptions.RequestException as exc:
        raise ChessAPIError(
            f"Network request failed: {exc}"
        ) from exc

    except Exception as exc:
        raise ChessAPIError(
            f"Unexpected error while retrieving Chess.com data: {exc}"
        ) from exc


def normalize_username(username):
    """Validate a Chess.com username before constructing API URLs."""
    username = username.strip()

    if not username:
        raise ValueError("Enter a Chess.com username.")

    if len(username) > 50:
        raise ValueError("The username is too long.")

    allowed = all(
        character.isalnum() or character in "_-"
        for character in username
    )

    if not allowed:
        raise ValueError(
            "Use only letters, numbers, underscores, and hyphens."
        )

    return username.lower()


def get_profile(username):
    """Return a validated Chess.com public profile."""
    url = f"{API_BASE}/player/{username}"
    profile = fetch_json(url)

    returned_username = profile.get("username")

    if not isinstance(returned_username, str) or not returned_username:
        raise ChessAPIError(
            "The profile response did not contain a valid username."
        )

    return profile


def get_stats(username):
    """Retrieve lifetime pool statistics."""
    url = f"{API_BASE}/player/{username}/stats"
    return fetch_json(url)


def get_monthly_archive(username, year, month):
    """Retrieve games from the requested month."""
    url = (
        f"{API_BASE}/player/{username}/games/"
        f"{year}/{month:02d}"
    )

    payload = fetch_json(url)
    games = payload.get("games", [])

    if not isinstance(games, list):
        raise ChessAPIError(
            "The monthly archive contains an invalid games collection."
        )

    return games


def get_recent_games(username, limit=5):
    """
    Load the current month's games, with a previous-month fallback
    when the current archive has no games.
    """
    now = datetime.now()
    attempts = [(now.year, now.month)]

    if now.month == 1:
        attempts.append((now.year - 1, 12))
    else:
        attempts.append((now.year, now.month - 1))

    errors = []

    for year, month in attempts:
        try:
            games = get_monthly_archive(username, year, month)

            valid_games = [
                game
                for game in games
                if isinstance(game, dict)
                and isinstance(game.get("pgn"), str)
                and game["pgn"].strip()
                and len(game["pgn"]) <= MAX_PGN_LENGTH
            ]

            valid_games.sort(
                key=lambda game: game.get("end_time", 0)
                if isinstance(game.get("end_time", 0), (int, float))
                else 0,
                reverse=True,
            )

            if valid_games:
                return valid_games[:limit], (year, month), None

        except ChessAPIError as exc:
            errors.append(str(exc))

    return [], None, (
        "; ".join(errors)
        if errors
        else "No games with usable PGN were found in the current "
             "or previous monthly archive."
    )


# ============================================================
# STATISTICS HELPERS
# ============================================================

def safe_int(value, default=0):
    """Convert numeric API values without breaking the UI."""
    try:
        return int(value)
    except (TypeError, ValueError, OverflowError):
        return default


def get_pool_stats(stats, pool_name):
    """Read a pool's current rating and lifetime record."""
    pool = stats.get(pool_name, {})

    if not isinstance(pool, dict):
        pool = {}

    last = pool.get("last", {})
    record = pool.get("record", {})

    if not isinstance(last, dict):
        last = {}

    if not isinstance(record, dict):
        record = {}

    rating = last.get("rating")
    rating = safe_int(rating, 0) if rating is not None else None

    wins = safe_int(record.get("win", 0))
    losses = safe_int(record.get("loss", 0))
    draws = safe_int(record.get("draw", 0))

    total = wins + losses + draws
    win_rate = (wins / total * 100) if total else 0.0

    return {
        "rating": rating,
        "wins": wins,
        "losses": losses,
        "draws": draws,
        "total": total,
        "win_rate": win_rate,
    }


def calculate_elo(rating, opponent_rating, score, k_factor):
    """
    Standard Elo update:
    R_new = R + K * (S - E)

    E = 1 / (1 + 10 ** ((R_opponent - R_player) / 400))
    """
    expected_score = 1.0 / (
        1.0 + 10.0 ** ((opponent_rating - rating) / 400.0)
    )

    change = k_factor * (score - expected_score)
    new_rating = rating + change

    return {
        "expected_score": expected_score,
        "change": change,
        "new_rating": new_rating,
    }


# ============================================================
# PGN PARSING AND BOARD RENDERING
# ============================================================

def parse_pgn(pgn_text):
    """
    Parse one PGN game. Malformed PGNs are rejected gracefully.
    The parser reads the mainline, not alternative variations.
    """
    if not isinstance(pgn_text, str) or not pgn_text.strip():
        raise ValueError("This match has no PGN text.")

    if len(pgn_text) > MAX_PGN_LENGTH:
        raise ValueError("This PGN exceeds the permitted size.")

    try:
        game = chess.pgn.read_game(io.StringIO(pgn_text))
    except Exception as exc:
        raise ValueError(f"PGN parsing failed: {exc}") from exc

    if game is None:
        raise ValueError("No valid chess game could be read from the PGN.")

    board = game.board()
    moves = []

    try:
        for move in game.mainline_moves():
            if move not in board.legal_moves:
                raise ValueError(
                    f"Illegal move encountered: {move.uci()}"
                )

            san = board.san(move)
            moves.append({
                "uci": move.uci(),
                "san": san,
            })
            board.push(move)

    except ValueError:
        raise

    except Exception as exc:
        raise ValueError(
            f"Could not read the game's mainline: {exc}"
        ) from exc

    return game, moves


def board_to_unicode(board, flipped=False):
    """
    Render a symmetric 8x8 Unicode chessboard.
    Alternating square backgrounds are represented by two symbols.
    """
    files = list(range(8))
    ranks = list(range(7, -1, -1))

    if flipped:
        files.reverse()
        ranks.reverse()

    light_square = "·"
    dark_square = " "
    lines = []

    lines.append("    " + "   ".join(
        chess.FILE_NAMES[file_index].upper()
        for file_index in files
    ))
    lines.append("  +" + "----" * 8 + "+")

    for rank in ranks:
        cells = []

        for file_index in files:
            square = chess.square(file_index, rank)
            piece = board.piece_at(square)

            if piece:
                symbol = PIECE_SYMBOLS[piece]
            else:
                symbol = (
                    light_square
                    if (file_index + rank) % 2 == 0
                    else dark_square
                )

            cells.append(f" {symbol} ")

        lines.append(
            f"{rank + 1} |" + "|".join(cells) + f"| {rank + 1}"
        )
        lines.append("  +" + "----" * 8 + "+")

    lines.append("    " + "   ".join(
        chess.FILE_NAMES[file_index].upper()
        for file_index in files
    ))

    return "\n".join(lines)


def get_game_result(game, username):
    """Explain the recorded result from the player's perspective."""
    headers = game.headers

    white = headers.get("White", "White")
    black = headers.get("Black", "Black")
    result = headers.get("Result", "*")

    if result == "1-0":
        winner = white
    elif result == "0-1":
        winner = black
    else:
        winner = None

    if result == "1/2-1/2":
        outcome = "Draw"
    elif result == "*":
        outcome = "Unknown / unfinished"
    elif winner and winner.lower() == username.lower():
        outcome = "Win"
    else:
        outcome = "Loss"

    return {
        "white": white,
        "black": black,
        "result": result,
        "outcome": outcome,
        "opening": headers.get("Opening", "Opening not supplied"),
        "date": headers.get("Date", "Date not supplied"),
        "time_control": headers.get("TimeControl", "Not supplied"),
        "termination": headers.get("Termination", "Not supplied"),
        "eco": headers.get("ECO", "Not supplied"),
    }


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("## ♟ Chess Companion")
    st.caption("Performance Lab · Elo Simulator · Board Explorer")
    st.divider()

    username_input = st.text_input(
        "Chess.com username",
        placeholder="Enter username",
        help="Enter your public Chess.com username.",
    )

    connect_clicked = st.button(
        "Connect profile",
        type="primary",
        use_container_width=True,
    )

    if connect_clicked:
        try:
            validated_username = normalize_username(username_input)
            st.session_state["chess_username"] = validated_username
            st.session_state["chess_connected"] = False
            st.session_state.pop("chess_connection_error", None)
        except ValueError as exc:
            st.session_state["chess_connection_error"] = str(exc)
            st.session_state["chess_connected"] = False

    if "chess_connection_error" in st.session_state:
        st.error(st.session_state["chess_connection_error"])

    st.divider()
    st.caption("Data source: Chess.com Public API")
    st.caption("Ratings are estimates for simulation purposes.")


# ============================================================
# CONNECTION AND PROFILE VALIDATION
# ============================================================

if not st.session_state.get("chess_username"):
    st.markdown(
        """
        <div class="hero">
            <div class="hero-label">Your chess performance workspace</div>
            <div class="hero-title">Play smarter. Analyze deeper.</div>
            <div class="hero-subtitle">
                Connect a public Chess.com profile to explore ratings,
                historical results, hypothetical Elo changes, and recent
                games on an interactive move-by-move board.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        "Enter a Chess.com username in the sidebar and select "
        "**Connect profile** to load the dashboard."
    )
    st.stop()


username = st.session_state["chess_username"]

try:
    with st.spinner(f"Connecting to Chess.com profile: {username}"):
        profile = get_profile(username)
        stats = get_stats(username)

    if not isinstance(stats, dict):
        raise ChessAPIError("The stats payload is invalid.")

    st.session_state["chess_connected"] = True
    st.session_state.pop("chess_connection_error", None)

except ChessAPIError as exc:
    st.session_state["chess_connected"] = False

    st.markdown(
        """
        <div class="hero">
            <div class="hero-label">Connection status</div>
            <div class="hero-title">Profile unavailable</div>
            <div class="hero-subtitle">
                The dashboard could not validate the requested account.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.error(str(exc))

    st.warning(
        "If this is a 404 error, check the spelling of the username "
        "and confirm that the Chess.com account exists. A missing stats "
        "resource can also occur if an endpoint is unavailable."
    )

    if st.button("Retry connection"):
        fetch_json.clear()
        st.rerun()

    st.stop()

except Exception as exc:
    st.session_state["chess_connected"] = False
    st.error(
        "An unexpected error occurred while initializing the dashboard."
    )
    st.caption(f"Diagnostic details: {exc}")

    if st.button("Retry connection"):
        fetch_json.clear()
        st.rerun()

    st.stop()


# ============================================================
# DASHBOARD HEADER
# ============================================================

display_name = profile.get("username", username)
player_title = profile.get("title")
country = profile.get("country", "")
joined_timestamp = profile.get("joined")

joined_date = "Unknown"

if isinstance(joined_timestamp, (int, float)):
    try:
        joined_date = datetime.fromtimestamp(
            joined_timestamp
        ).strftime("%b %Y")
    except (ValueError, OSError, OverflowError):
        joined_date = "Unknown"

avatar_url = profile.get("avatar")
profile_url = f"https://www.chess.com/member/{username}"

st.markdown(
    f"""
    <div class="hero">
        <div class="hero-label">Chess.com / Performance Lab</div>
        <div class="hero-title">Welcome, {display_name}</div>
        <div class="hero-subtitle">
            {'Title: ' + str(player_title) + ' · ' if player_title else ''}
            {'Country: ' + str(country) + ' · ' if country else ''}
            Member since {joined_date}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

header_col1, header_col2 = st.columns([3, 1])

with header_col1:
    st.markdown(f"**Connected account:** `{username}`")

with header_col2:
    st.link_button(
        "Open Chess.com profile ↗",
        profile_url,
        use_container_width=True,
    )

st.divider()


# ============================================================
# LOAD RATING DATA
# ============================================================

pool_data = {
    pool: get_pool_stats(stats, api_key)
    for pool, api_key in TIME_CONTROLS.items()
}


# ============================================================
# TABS
# ============================================================

tab_performance, tab_elo, tab_board = st.tabs([
    "📊 Performance Insights",
    "🎯 Predictive Match Elo",
    "♟ Interactive Board Engine",
])


# ============================================================
# TAB 1: PERFORMANCE INSIGHTS
# ============================================================

with tab_performance:
    st.subheader("Performance overview")
    st.caption(
        "Current ratings and lifetime win, loss, and draw records "
        "reported by Chess.com."
    )

    pool_cols = st.columns(3)

    for column, pool_name in zip(
        pool_cols,
        ["Blitz", "Rapid", "Bullet"],
    ):
        data = pool_data[pool_name]

        with column:
            rating_text = (
                f"{data['rating']:,}"
                if data["rating"] is not None
                else "N/A"
            )

            st.markdown(
                f'<div class="section-label">{pool_name} rating</div>',
                unsafe_allow_html=True,
            )
            st.metric(
                label="Current published rating",
                value=rating_text,
            )

            record_cols = st.columns(3)

            with record_cols[0]:
                st.metric("Wins", f"{data['wins']:,}")

            with record_cols[1]:
                st.metric("Losses", f"{data['losses']:,}")

            with record_cols[2]:
                st.metric("Draws", f"{data['draws']:,}")

            st.metric(
                "Games recorded",
                f"{data['total']:,}",
            )

            st.metric(
                "Historical win rate",
                f"{data['win_rate']:.1f}%",
            )

            if data["total"] == 0:
                st.caption(
                    "No lifetime record is available for this pool."
                )

    st.divider()
    st.subheader("Rating pool comparison")

    comparison_rows = []

    for pool_name in ["Blitz", "Rapid", "Bullet"]:
        data = pool_data[pool_name]

        comparison_rows.append({
            "Time control": pool_name,
            "Rating": (
                data["rating"]
                if data["rating"] is not None
                else "N/A"
            ),
            "Wins": data["wins"],
            "Losses": data["losses"],
            "Draws": data["draws"],
            "Total games": data["total"],
            "Win rate": f"{data['win_rate']:.1f}%",
        })

    st.dataframe(
        comparison_rows,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        "These records reflect the statistics exposed by the API; "
        "they are not a reconstruction of every individual game."
    )


# ============================================================
# TAB 2: PREDICTIVE MATCH ELO
# ============================================================

with tab_elo:
    st.subheader("Elo adjustment simulator")

    st.write(
        "Estimate how a single hypothetical game changes your rating "
        "under the standard Elo rating formula."
    )

    elo_col1, elo_col2 = st.columns(2)

    with elo_col1:
        selected_pool = st.selectbox(
            "Select your rating pool",
            ["Blitz", "Rapid", "Bullet"],
            key="elo_pool",
        )

        pool_rating = pool_data[selected_pool]["rating"]

        if pool_rating is None:
            st.warning(
                f"No published {selected_pool} rating was found. "
                "Enter a starting rating manually."
            )
            default_rating = 1200
        else:
            default_rating = pool_rating

        player_rating = st.number_input(
            "Your starting rating",
            min_value=0,
            max_value=4000,
            value=int(default_rating),
            step=1,
            key=f"elo_rating_{selected_pool}",
        )

    with elo_col2:
        opponent_rating = st.number_input(
            "Opponent's rating",
            min_value=0,
            max_value=4000,
            value=1200,
            step=1,
            key="elo_opponent_rating",
        )

        k_factor = st.slider(
            "K-factor",
            min_value=16,
            max_value=32,
            value=24,
            step=1,
            help=(
                "A larger K-factor produces larger rating changes. "
                "Actual K-factor policies depend on the rating system."
            ),
        )

    expected_score = 1.0 / (
        1.0 + 10.0 ** (
            (opponent_rating - player_rating) / 400.0
        )
    )

    st.markdown("#### Match expectation")

    expectation_col1, expectation_col2, expectation_col3 = st.columns(3)

    with expectation_col1:
        st.metric(
            "Expected score",
            f"{expected_score * 100:.1f}%",
        )

    with expectation_col2:
        st.metric(
            "Opponent rating",
            f"{opponent_rating:,}",
        )

    with expectation_col3:
        st.metric(
            "Rating difference",
            f"{player_rating - opponent_rating:+,}",
        )

    st.divider()
    st.markdown("#### Outcome projections")

    outcome_definitions = [
        ("If You Win", 1.0),
        ("If You Draw", 0.5),
        ("If You Lose", 0.0),
    ]

    outcome_cols = st.columns(3)

    for column, (label, score) in zip(
        outcome_cols,
        outcome_definitions,
    ):
        result = calculate_elo(
            rating=player_rating,
            opponent_rating=opponent_rating,
            score=score,
            k_factor=k_factor,
        )

        with column:
            st.metric(
                label=label,
                value=f"{result['new_rating']:.2f}",
                delta=f"{result['change']:+.2f} points",
            )

    with st.expander("How is this calculated?"):
        st.latex(
            r"E_A = \frac{1}{1 + 10^{(R_B-R_A)/400}}"
        )
        st.latex(
            r"R'_A = R_A + K(S_A-E_A)"
        )

        st.write(
            "E_A is your expected score, R_A is your starting rating, "
            "R_B is the opponent's rating, K is the selected K-factor, "
            "and S_A is the actual score: 1 for a win, 0.5 for a draw, "
            "and 0 for a loss."
        )

        st.warning(
            "This is a mathematical simulation, not an official "
            "Chess.com rating forecast. Chess.com uses its own rating "
            "system and policies, which may differ from this simplified "
            "standard Elo model."
        )


# ============================================================
# TAB 3: INTERACTIVE BOARD ENGINE
# ============================================================

with tab_board:
    st.subheader("Interactive game explorer")
    st.caption(
        "Browse recent archived games and step through their mainline "
        "moves, one ply at a time."
    )

    load_col1, load_col2 = st.columns([3, 1])

    with load_col1:
        load_games_clicked = st.button(
            "Load recent games",
            type="primary",
            use_container_width=True,
        )

    with load_col2:
        refresh_games_clicked = st.button(
            "Refresh data",
            use_container_width=True,
        )

    if refresh_games_clicked:
        fetch_json.clear()
        st.session_state.pop("recent_games", None)
        st.session_state.pop("recent_games_period", None)
        st.session_state.pop("recent_games_error", None)
        load_games_clicked = True

    if load_games_clicked or "recent_games" not in st.session_state:
        with st.spinner("Loading recent monthly game archives..."):
            try:
                recent_games, archive_period, archive_error = (
                    get_recent_games(username, limit=5)
                )

                st.session_state["recent_games"] = recent_games
                st.session_state["recent_games_period"] = archive_period
                st.session_state["recent_games_error"] = archive_error

            except Exception as exc:
                st.session_state["recent_games"] = []
                st.session_state["recent_games_period"] = None
                st.session_state["recent_games_error"] = (
                    f"Could not load game archives: {exc}"
                )

    recent_games = st.session_state.get("recent_games", [])
    archive_period = st.session_state.get("recent_games_period")
    archive_error = st.session_state.get("recent_games_error")

    if archive_period:
        st.caption(
            f"Archive loaded: {archive_period[0]}-{archive_period[1]:02d}"
        )

    if not recent_games:
        st.info(
            "No recent games with usable PGN data are available."
        )

        if archive_error:
            st.caption(archive_error)

        st.stop()

    def game_label(index, game_data):
        """Create a safe, readable label for an archived match."""
        try:
            game, _ = parse_pgn(game_data.get("pgn", ""))
            headers = game.headers

            white = headers.get("White", "White")
            black = headers.get("Black", "Black")
            result = headers.get("Result", "*")

            timestamp = game_data.get("end_time")
            date_text = "Unknown date"

            if isinstance(timestamp, (int, float)):
                try:
                    date_text = datetime.fromtimestamp(
                        timestamp
                    ).strftime("%Y-%m-%d")
                except (ValueError, OSError, OverflowError):
                    pass

            return (
                f"{index + 1}. {white} vs {black} "
                f"({result}) · {date_text}"
            )

        except Exception:
            return f"{index + 1}. Unreadable archived game"

    game_options = list(range(len(recent_games)))

    selected_game_index = st.selectbox(
        "Select a recent match",
        options=game_options,
        format_func=lambda index: game_label(
            index,
            recent_games[index],
        ),
        key="selected_recent_game",
    )

    selected_game_data = recent_games[selected_game_index]

    try:
        game, moves = parse_pgn(selected_game_data.get("pgn", ""))

        metadata = get_game_result(game, username)

        st.markdown("#### Match details")

        details_col1, details_col2, details_col3 = st.columns(3)

        with details_col1:
            st.metric("Your recorded result", metadata["outcome"])
            st.caption(
                f"White: {metadata['white']}\n\n"
                f"Black: {metadata['black']}"
            )

        with details_col2:
            st.metric("Final PGN result", metadata["result"])
            st.caption(f"Date: {metadata['date']}")
            st.caption(f"Time control: {metadata['time_control']}")

        with details_col3:
            st.metric("Mainline plies", len(moves))
            st.caption(f"Opening: {metadata['opening']}")
            st.caption(f"ECO: {metadata['eco']}")

        st.divider()
        st.markdown("#### Board position")

        move_number = st.slider(
            "Move through the game",
            min_value=0,
            max_value=len(moves),
            value=0,
            step=1,
            help=(
                "Each step represents one ply: one move by either White "
                "or Black. Position zero is the initial board."
            ),
            key=f"board_move_{selected_game_index}",
        )

        board = game.board()

        for move_data in moves[:move_number]:
            board.push_uci(move_data["uci"])

        board_col, info_col = st.columns([3, 2])

        with board_col:
            st.code(
                board_to_unicode(board),
                language=None,
                line_numbers=False,
            )

            st.markdown(
                '<div class="board-caption">'
                'Unicode chessboard · White at the bottom · '
                'Move-by-move mainline navigation'
                '</div>',
                unsafe_allow_html=True,
            )

        with info_col:
            st.markdown("##### Position information")

            if move_number == 0:
                st.info("Initial position")
                current_move_text = "No moves played"
            else:
                current_move = moves[move_number - 1]
                current_move_text = current_move["san"]

                side_to_move = (
                    "White to move"
                    if board.turn == chess.WHITE
                    else "Black to move"
                )

                st.metric("Last move", current_move_text)
                st.caption(side_to_move)

            st.text_input(
                "Current FEN",
                value=board.fen(),
                disabled=True,
                key=f"fen_{selected_game_index}_{move_number}",
            )

            st.text_input(
                "Position",
                value=(
                    "Starting position"
                    if move_number == 0
                    else f"After ply {move_number}"
                ),
                disabled=True,
                key=f"position_{selected_game_index}_{move_number}",
            )

            if board.is_check():
                st.warning("The side to move is in check.")

            if board.is_checkmate():
                st.success("Checkmate position.")

            elif board.is_stalemate():
                st.info("Stalemate position.")

            elif board.is_game_over():
                st.info(
                    f"Game-ending position: {board.result()}"
                )

        st.divider()
        st.markdown("#### Mainline move list")

        if not moves:
            st.info("This game has no recorded mainline moves.")
        else:
            san_board = game.board()
            san_moves = []

            for index, move in enumerate(game.mainline_moves()):
                san = san_board.san(move)
                san_moves.append((index + 1, san))
                san_board.push(move)

            formatted_moves = []

            for index in range(0, len(san_moves), 2):
                white_move_number = index // 2 + 1
                white_san = san_moves[index][1]

                if index + 1 < len(san_moves):
                    black_san = san_moves[index + 1][1]
                else:
                    black_san = ""

                formatted_moves.append(
                    f"{white_move_number}. {white_san} {black_san}"
                )

            st.code(
                "\n".join(formatted_moves),
                language=None,
                line_numbers=False,
            )

        with st.expander("Raw PGN"):
            st.code(
                selected_game_data.get("pgn", ""),
                language=None,
            )

    except (ValueError, TypeError, KeyError) as exc:
        st.error(
            "This archived game could not be parsed safely."
        )
        st.caption(str(exc))

    except Exception as exc:
        st.error(
            "An unexpected error occurred while rendering this game."
        )
        st.caption(str(exc))


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Chess Companion · Built with Streamlit, Requests, and python-chess. "
    "Public API data can be delayed, incomplete, or unavailable. "
    "Elo predictions are illustrative and are not official Chess.com "
    "rating calculations."
)
