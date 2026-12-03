import io
import datetime

import requests
import streamlit as st
import chess
import chess.pgn

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Chess.com Companion",
    page_icon="♟️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom dark gaming theme
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
    .stApp {
        background-color: #121212;
        color: #E8E8E8;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        padding-left: 3rem;
        padding-right: 3rem;
    }
    section[data-testid="stSidebar"] {
        background-color: #181818;
        border-right: 1px solid #2A2A2A;
    }
    h1, h2, h3, h4 {
        color: #FFFFFF;
        letter-spacing: 0.4px;
    }
    .hero-title {
        font-size: 2.3rem;
        font-weight: 800;
        color: #FFFFFF;
        margin-bottom: 0.1rem;
    }
    .hero-title span {
        color: #81B64C;
    }
    .hero-sub {
        color: #9A9A9A;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #1E1E1E, #171717);
        border: 1px solid #2E2E2E;
        border-left: 4px solid #81B64C;
        border-radius: 12px;
        padding: 16px 18px;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.45);
    }
    div[data-testid="stMetricLabel"] {
        color: #A8A8A8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        font-size: 0.75rem;
    }
    div[data-testid="stMetricValue"] {
        color: #81B64C;
        font-weight: 800;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 1px solid #2A2A2A;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #1A1A1A;
        border-radius: 10px 10px 0 0;
        padding: 12px 22px;
        color: #B5B5B5;
        font-weight: 600;
        border: 1px solid #2A2A2A;
        border-bottom: none;
    }
    .stTabs [aria-selected="true"] {
        background-color: #81B64C !important;
        color: #121212 !important;
    }
    .pool-header {
        font-size: 1.15rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.6rem;
        padding-bottom: 0.3rem;
        border-bottom: 2px solid #81B64C;
        display: inline-block;
    }
    .stCodeBlock, pre, code {
        font-family: "DejaVu Sans Mono", "Menlo", "Consolas", monospace !important;
    }
    div[data-testid="stCodeBlock"] pre {
        background-color: #0C0C0C !important;
        border: 1px solid #2E2E2E;
        border-radius: 12px;
        font-size: 1.35rem;
        line-height: 1.5;
        padding: 18px;
    }
    .stButton > button {
        background-color: #81B64C;
        color: #121212;
        font-weight: 700;
        border: none;
        border-radius: 8px;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# API configuration
# ---------------------------------------------------------------------------
API_BASE = "https://api.chess.com/pub/player"
REQUEST_HEADERS = {
    "User-Agent": "ChessCompanionDashboard/1.0 (Streamlit app; contact: chess-companion@example.com)",
    "Accept": "application/json",
}
REQUEST_TIMEOUT = 12

POOL_KEYS = {
    "Blitz": "chess_blitz",
    "Rapid": "chess_rapid",
    "Bullet": "chess_bullet",
}

PIECE_SYMBOLS = {
    "K": "♔",
    "Q": "♕",
    "R": "♖",
    "B": "♗",
    "N": "♘",
    "P": "♙",
    "k": "♚",
    "q": "♛",
    "r": "♜",
    "b": "♝",
    "n": "♞",
    "p": "♟",
}


class ApiError(Exception):
    """Raised for any failed Chess.com API interaction."""

    def __init__(self, message, status=None):
        super().__init__(message)
        self.message = message
        self.status = status


@st.cache_data(ttl=300, show_spinner=False)
def cached_get(url):
    """Perform a GET request and return parsed JSON. Raises ApiError on failure.

    Exceptions are never cached by Streamlit, so transient failures are retried.
    """
    try:
        response = requests.get(url, headers=REQUEST_HEADERS, timeout=REQUEST_TIMEOUT)
    except requests.exceptions.Timeout:
        raise ApiError("The request to Chess.com timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        raise ApiError("Could not connect to Chess.com. Check your internet connection.")
    except requests.exceptions.RequestException as exc:
        raise ApiError(f"Network error while contacting Chess.com: {exc}")

    if response.status_code == 404:
        raise ApiError("Resource not found.", status=404)
    if response.status_code == 429:
        raise ApiError("Chess.com rate limit reached. Please wait a moment and retry.", status=429)
    if response.status_code != 200:
        raise ApiError(
            f"Chess.com returned an unexpected status code: {response.status_code}.",
            status=response.status_code,
        )

    try:
        payload = response.json()
    except ValueError:
        raise ApiError("Chess.com returned a response that could not be parsed as JSON.")

    if not isinstance(payload, dict):
        raise ApiError("Chess.com returned an unexpected payload structure.")

    return payload


def safe_fetch(url):
    """Wrapper returning (data, error) so the UI never crashes."""
    try:
        return cached_get(url), None
    except ApiError as err:
        return None, err
    except Exception as exc:
        return None, ApiError(f"Unexpected error: {exc}")


def is_valid_username(name):
    """Chess.com usernames only contain letters, digits, underscores, and hyphens."""
    if not name:
        return False
    allowed = set("abcdefghijklmnopqrstuvwxyz0123456789_-")
    return all(ch in allowed for ch in name.lower())


def get_month_candidates():
    """Return (current_year, current_month) and previous month for fallback."""
    now = datetime.datetime.now(datetime.timezone.utc)
    first_of_month = now.replace(day=1)
    prev = first_of_month - datetime.timedelta(days=1)
    return (now.year, now.month), (prev.year, prev.month)


def fetch_monthly_games(username):
    """Fetch the current month's archive; fall back to the previous month if empty.

    Returns (games_list, label, note).
    """
    (cur_year, cur_month), (prev_year, prev_month) = get_month_candidates()

    url_current = f"{API_BASE}/{username}/games/{cur_year}/{cur_month:02d}"
    data, err = safe_fetch(url_current)
    games = []
    if data is not None:
        raw = data.get("games", [])
        if isinstance(raw, list):
            games = [g for g in raw if isinstance(g, dict) and g.get("pgn")]
    if games:
        return games, f"{cur_year}-{cur_month:02d}", None

    url_prev = f"{API_BASE}/{username}/games/{prev_year}/{prev_month:02d}"
    data_prev, err_prev = safe_fetch(url_prev)
    games_prev = []
    if data_prev is not None:
        raw_prev = data_prev.get("games", [])
        if isinstance(raw_prev, list):
            games_prev = [g for g in raw_prev if isinstance(g, dict) and g.get("pgn")]
    if games_prev:
        note = (
            f"No games found for the current month ({cur_year}-{cur_month:02d}); "
            f"showing the previous month ({prev_year}-{prev_month:02d}) instead."
        )
        return games_prev, f"{prev_year}-{prev_month:02d}", note

    if err is not None and err.status not in (404, None):
        return [], f"{cur_year}-{cur_month:02d}", err.message
    return [], f"{cur_year}-{cur_month:02d}", None


def extract_pool(stats, key):
    """Safely extract rating and record data from a stats pool."""
    pool = stats.get(key)
    if not isinstance(pool, dict):
        return None

    last = pool.get("last") if isinstance(pool.get("last"), dict) else {}
    best = pool.get("best") if isinstance(pool.get("best"), dict) else {}
    record = pool.get("record") if isinstance(pool.get("record"), dict) else {}

    def to_int(value, default=0):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    rating = last.get("rating")
    return {
        "rating": to_int(rating, None) if rating is not None else None,
        "best": to_int(best.get("rating"), None) if best.get("rating") is not None else None,
        "win": to_int(record.get("win")),
        "loss": to_int(record.get("loss")),
        "draw": to_int(record.get("draw")),
    }


def elo_expected(own_rating, opp_rating):
    """Official Elo expected score: E = 1 / (1 + 10^((Ro - Rp) / 400))."""
    return 1.0 / (1.0 + 10.0 ** ((opp_rating - own_rating) / 400.0))


def elo_new_rating(own_rating, opp_rating, k_factor, score):
    """Official Elo update: R' = R + K * (S - E)."""
    expected = elo_expected(own_rating, opp_rating)
    return own_rating + k_factor * (score - expected)


def render_board(board, flipped=False):
    """Render a chess.Board as a unicode ASCII block with a checkerboard pattern."""
    ranks = list(range(8)) if flipped else list(range(7, -1, -1))
    files = list(range(7, -1, -1)) if flipped else list(range(8))

    lines = []
    lines.append("  ┌" + "─" * 24 + "┐")
    for rank in ranks:
        cells = []
        for file_idx in files:
            square = chess.square(file_idx, rank)
            piece = board.piece_at(square)
            is_dark = (file_idx + rank) % 2 == 0
            if piece is not None:
                symbol = PIECE_SYMBOLS.get(piece.symbol(), "?")
                cells.append(f" {symbol} ")
            elif is_dark:
                cells.append(" · ")
            else:
                cells.append("   ")
        lines.append(f"{rank + 1} │" + "".join(cells) + "│")
    lines.append("  └" + "─" * 24 + "┘")
    lines.append("   " + "".join(f" {chess.FILE_NAMES[f]} " for f in files))
    return "\n".join(lines)


def game_label(game):
    """Build a readable label for a game entry from the archive."""
    try:
        white = game.get("white", {}) or {}
        black = game.get("black", {}) or {}
        w_name = white.get("username", "White")
        b_name = black.get("username", "Black")
        w_rating = white.get("rating", "?")
        b_rating = black.get("rating", "?")
        time_class = str(game.get("time_class", "game")).capitalize()
        end_time = game.get("end_time")
        when = ""
        if isinstance(end_time, (int, float)):
            when = datetime.datetime.fromtimestamp(
                end_time, tz=datetime.timezone.utc
            ).strftime("%b %d %H:%M UTC")
        return f"{w_name} ({w_rating}) vs {b_name} ({b_rating}) · {time_class} · {when}"
    except Exception:
        return "Game"


def parse_game(pgn_text):
    """Securely parse a PGN string. Returns (game, error_message)."""
    try:
        game = chess.pgn.read_game(io.StringIO(pgn_text))
    except Exception as exc:
        return None, f"Failed to parse PGN: {exc}"
    if game is None:
        return None, "The PGN data was empty or unreadable."
    return game, None


def board_at_step(game, moves, step):
    """Replay the mainline to the given step. Returns (board, last_san, last_move_number_text)."""
    board = game.board()
    last_san = None
    last_info = None
    for index, move in enumerate(moves[:step]):
        try:
            san = board.san(move)
            move_number = board.fullmove_number
            side = "White" if board.turn == chess.WHITE else "Black"
            board.push(move)
        except Exception:
            break
        last_san = san
        last_info = f"{move_number}. {side}"
    return board, last_san, last_info


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="hero-title">♟️ Chess.com <span>Companion</span></div>'
    '<div class="hero-sub">Performance dashboard · Elo predictor · Interactive game replay</div>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("### 🔎 Player Lookup")
    raw_username = st.text_input(
        "Chess.com username",
        value="",
        placeholder="e.g. hikaru",
        help="Enter a public Chess.com username.",
    )
    st.caption("Data is fetched live from the Chess.com public API and cached for 5 minutes.")

username = raw_username.strip().lower()

if not username:
    st.info("👈 Enter a Chess.com username in the sidebar to load the dashboard.")
    st.stop()

if not is_valid_username(username):
    st.error("Invalid username. Use only letters, numbers, underscores, and hyphens.")
    st.stop()

# ---------------------------------------------------------------------------
# Fetch profile stats
# ---------------------------------------------------------------------------
with st.spinner(f"Loading profile for {username}..."):
    stats_url = f"{API_BASE}/{username}/stats"
    stats_data, stats_error = safe_fetch(stats_url)

if stats_error is not None:
    if stats_error.status == 404:
        st.error(
            f"❌ No Chess.com account was found for **{username}**. "
            "Please check the spelling and try again."
        )
    else:
        st.error(f"⚠️ {stats_error.message}")
    st.stop()

pools = {}
for pool_name, pool_key in POOL_KEYS.items():
    pools[pool_name] = extract_pool(stats_data, pool_key)

if all(value is None for value in pools.values()):
    st.warning(
        f"The account **{username}** exists but has no Blitz, Rapid, or Bullet statistics yet."
    )
    st.stop()

st.success(f"✅ Connected to Chess.com profile: **{username}**")

# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------
tab_perf, tab_elo, tab_board = st.tabs(
    ["📊 Performance Insights", "🎯 Predictive Match Elo", "♞ Interactive Board Engine"]
)

# ---------------------------------------------------------------------------
# Tab 1: Performance Insights
# ---------------------------------------------------------------------------
with tab_perf:
    st.markdown("#### Live Ratings & Historical Record")
    cols = st.columns(3, gap="large")
    for col, pool_name in zip(cols, ["Blitz", "Rapid", "Bullet"]):
        with col:
            st.markdown(f'<div class="pool-header">{pool_name}</div>', unsafe_allow_html=True)
            pool = pools.get(pool_name)
            if pool is None:
                st.info(f"No {pool_name} games played yet.")
                continue

            rating_display = pool["rating"] if pool["rating"] is not None else "N/A"
            delta_text = None
            if pool["rating"] is not None and pool["best"] is not None:
                diff = pool["rating"] - pool["best"]
                delta_text = f"{diff} vs peak ({pool['best']})"
            st.metric("Current Rating", rating_display, delta=delta_text)

            w_col, l_col, d_col = st.columns(3)
            w_col.metric("Wins", f"{pool['win']:,}")
            l_col.metric("Losses", f"{pool['loss']:,}")
            d_col.metric("Draws", f"{pool['draw']:,}")

            total = pool["win"] + pool["loss"] + pool["draw"]
            if total > 0:
                win_rate = pool["win"] / total * 100.0
                st.caption(f"{total:,} total games · {win_rate:.1f}% win rate")
            else:
                st.caption("No recorded games.")

# ---------------------------------------------------------------------------
# Tab 2: Predictive Match Elo
# ---------------------------------------------------------------------------
with tab_elo:
    st.markdown("#### Elo Adjustment Simulator")

    available_pools = [
        name for name in ["Blitz", "Rapid", "Bullet"]
        if pools.get(name) is not None and pools[name]["rating"] is not None
    ]

    if not available_pools:
        st.warning("No active ratings are available to simulate.")
    else:
        sel_col, opp_col, k_col = st.columns(3, gap="large")
        with sel_col:
            chosen_pool = st.selectbox(
                "Rating pool (base rating)",
                options=available_pools,
                format_func=lambda name: f"{name} — {pools[name]['rating']}",
            )
            base_rating = int(pools[chosen_pool]["rating"])
            st.metric("Your Base Rating", base_rating)
        with opp_col:
            opponent_rating = st.number_input(
                "Opponent's Rating",
                min_value=100,
                max_value=3500,
                value=min(max(base_rating, 100), 3500),
                step=1,
                format="%d",
            )
        with k_col:
            k_factor = st.slider("K-Factor", min_value=16, max_value=32, value=20, step=1)

        expected = elo_expected(base_rating, int(opponent_rating))
        st.caption(
            f"Expected score vs. a {int(opponent_rating)}-rated opponent: "
            f"**{expected:.3f}** (≈ {expected * 100:.1f}% win expectancy)"
        )

        outcomes = {
            "If You Win": 1.0,
            "If You Draw": 0.5,
            "If You Lose": 0.0,
        }
        result_cols = st.columns(3, gap="large")
        for res_col, (label, score) in zip(result_cols, outcomes.items()):
            new_rating = elo_new_rating(base_rating, int(opponent_rating), k_factor, score)
            change = new_rating - base_rating
            with res_col:
                st.metric(
                    label,
                    f"{int(round(new_rating))}",
                    delta=f"{change:+.1f}",
                )

        st.markdown(
            "<small style='color:#8A8A8A'>Formula: E = 1 / (1 + 10^((R<sub>opp</sub> − R<sub>you</sub>) / 400)) "
            "· R′ = R + K × (S − E), where S = 1 (win), 0.5 (draw), 0 (loss).</small>",
            unsafe_allow_html=True,
        )

# ---------------------------------------------------------------------------
# Tab 3: Interactive Board Engine
# ---------------------------------------------------------------------------
with tab_board:
    st.markdown("#### Game Replay")

    with st.spinner("Fetching recent games..."):
        games, archive_label, archive_note = fetch_monthly_games(username)

    if archive_note:
        st.info(archive_note)

    if not games:
        st.warning(
            f"No playable games were found in the recent archive ({archive_label}) for **{username}**."
        )
    else:
        recent_games = list(reversed(games))[:5]

        selected_index = st.selectbox(
            "Select one of the 5 most recent games",
            options=list(range(len(recent_games))),
            format_func=lambda idx: game_label(recent_games[idx]),
        )

        selected_game = recent_games[selected_index]
        parsed_game, parse_error = parse_game(selected_game.get("pgn", ""))

        if parse_error is not None:
            st.error(parse_error)
        else:
            try:
                mainline_moves = list(parsed_game.mainline_moves())
            except Exception as exc:
                mainline_moves = []
                st.error(f"Could not read the move list: {exc}")

            total_moves = len(mainline_moves)
            headers = parsed_game.headers

            info_cols = st.columns(4)
            info_cols[0].metric("White", headers.get("White", "?"))
            info_cols[1].metric("Black", headers.get("Black", "?"))
            info_cols[2].metric("Result", headers.get("Result", "?"))
            info_cols[3].metric("Total Half-Moves", total_moves)

            if total_moves == 0:
                st.warning("This game has no recorded moves to display.")
            else:
                control_col, flip_col = st.columns([4, 1])
                with control_col:
                    step = st.slider(
                        "Move step (0 = starting position)",
                        min_value=0,
                        max_value=total_moves,
                        value=0,
                        step=1,
                        key=f"move_step_{archive_label}_{selected_index}",
                    )
                with flip_col:
                    flipped = st.checkbox(
                        "Flip board",
                        value=False,
                        key=f"flip_{archive_label}_{selected_index}",
                    )

                board, last_san, last_info = board_at_step(parsed_game, mainline_moves, step)

                board_col, detail_col = st.columns([3, 2], gap="large")
                with board_col:
                    st.code(render_board(board, flipped=flipped), language="text")
                with detail_col:
                    if step == 0:
                        st.metric("Last Move", "Start")
                    else:
                        st.metric("Last Move", last_san if last_san else "?")
                        if last_info:
                            st.caption(f"Played as {last_info}")
                    st.metric("Move Progress", f"{step} / {total_moves}")
                    st.metric("Side to Move", "White" if board.turn == chess.WHITE else "Black")

                    if board.is_checkmate():
                        st.error("Checkmate!")
                    elif board.is_check():
                        st.warning("Check!")
                    elif board.is_stalemate():
                        st.info("Stalemate.")
                    elif board.is_insufficient_material():
                        st.info("Insufficient material.")

                    with st.expander("FEN"):
                        st.code(board.fen(), language="text")