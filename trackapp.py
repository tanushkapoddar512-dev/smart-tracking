import time
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Smart Transit Tracker", layout="wide")

ANCHOR_COORDS = {
    "Dakshineswar": (22.6553, 88.3578),
    "Dankuni": (22.6713, 88.2991),
    "Bally Halt": (22.6542, 88.3418),
    "Nimta": (22.6775, 88.4042),
    "Belghoria": (22.6579, 88.3847),
    "Dunlop": (22.6538, 88.3786),
    "Bonhooghly": (22.6546, 88.3712),
    "Sinthee": (22.6345, 88.3775),
    "Chiriamore": (22.6168, 88.3742),
    "Tala Post Office": (22.6098, 88.3728),
    "Shyambazar": (22.6014, 88.3702),
    "Khanna": (22.5926, 88.3725),
    "Gouribari": (22.5964, 88.3686),
    "Nagerbazar": (22.6258, 88.4046),
    "Airport Gate 1": (22.6420, 88.4312),
    "Bangur": (22.6067, 88.4063),
    "Lake Town": (22.6004, 88.4018),
    "Ultadanga": (22.5914, 88.3964),
    "Hudco More": (22.5872, 88.4095),
    "Central Park": (22.5877, 88.4148),
    "Karunamoyee": (22.5839, 88.4234),
    "Wipro More": (22.5754, 88.4285),
    "Techno More": (22.5758, 88.4270),
    "College More": (22.5736, 88.4310),
    "Sector V": (22.5697, 88.4331),
    "New Town": (22.5806, 88.4744),
    "Shapoorji": (22.5734, 88.5082),
    "Chingrighata": (22.5594, 88.4112),
    "Science City": (22.5396, 88.3968),
    "Ruby": (22.5150, 88.4017),
    "Sealdah": (22.5697, 88.3698),
    "Esplanade": (22.5667, 88.3522),
    "Babughat": (22.5724, 88.3426),
    "Howrah Station": (22.5839, 88.3426),
    "Kamarhati": (22.6711, 88.3746),
    "Gariahat": (22.5196, 88.3647),
    "Jadavpur": (22.4989, 88.3714),
    "Golf Green": (22.4981, 88.3665),
    "Alipore Zoo": (22.5364, 88.3324),
    "New Alipore": (22.5096, 88.3321),
    "Ajaynagar": (22.4908, 88.3941),
}


def seed_network():
    now = time.time()
    routes = {
        "32A": {
            "label": "Dakshineswar - Dunlop - Sinthee - Shyambazar - Ultadanga - Sector V",
            "stops": [
                ("Dakshineswar", 0.0),
                ("Dunlop", 2.1),
                ("Bonhooghly", 2.9),
                ("Handicap More", 3.6),
                ("Ananya", 4.2),
                ("Tobin Road", 4.8),
                ("Sinthee", 5.5),
                ("Rabindra Bharati", 6.2),
                ("Chiriamore", 7.1),
                ("Pikepara", 7.7),
                ("Tala Post Office", 8.3),
                ("Shyambazar", 9.1),
                ("Khanna", 10.1),
                ("Gouribari", 10.7),
                ("Bidhannagar", 12.2),
                ("Ultadanga", 13.0),
                ("Hudco More", 14.3),
                ("Amul", 15.1),
                ("Sushrut Eye Hospital", 15.8),
                ("Wipro More", 16.9),
                ("Techno More", 17.5),
                ("College More", 18.2),
                ("Sector V", 19.0),
            ],
        },
        "201": {
            "label": "Nimta - Belghoria - Dunlop - Sinthee - Shyambazar - Ultadanga - Sector V",
            "stops": [
                ("Nimta", 0.0),
                ("Belghoria", 2.6),
                ("Dunlop", 5.0),
                ("Bonhooghly", 5.8),
                ("Sinthee", 8.2),
                ("Chiriamore", 9.8),
                ("Shyambazar", 11.8),
                ("Khanna", 12.8),
                ("Ultadanga", 15.7),
                ("Karunamoyee", 18.8),
                ("Wipro More", 19.8),
                ("Techno More", 20.4),
                ("College More", 21.1),
                ("Sector V", 21.9),
            ],
        },
        "206": {
            "label": "Ajaynagar - Ruby - Science City - Ultadanga - Shyambazar - Dunlop",
            "stops": [
                ("Ajaynagar", 0.0),
                ("Ruby", 3.2),
                ("Science City", 6.5),
                ("Chingrighata", 9.1),
                ("Ultadanga", 13.4),
                ("Khanna", 16.3),
                ("Shyambazar", 17.3),
                ("Chiriamore", 19.3),
                ("Sinthee", 20.9),
                ("Dunlop", 24.0),
            ],
        },
        "214": {
            "label": "Sajirhat - Kamarhati - Dunlop - Sinthee - Shyambazar - Esplanade - Babughat",
            "stops": [
                ("Sajirhat", 0.0),
                ("Kamarhati", 6.5),
                ("Dunlop", 9.8),
                ("Bonhooghly", 10.6),
                ("Tobin Road", 12.4),
                ("Sinthee", 13.1),
                ("Chiriamore", 14.7),
                ("Shyambazar", 16.7),
                ("Sovabazar", 18.0),
                ("Girish Park", 19.5),
                ("Esplanade", 22.4),
                ("Babughat", 24.0),
            ],
        },
        "214A": {
            "label": "Sodepur - Kamarhati - Dunlop - Sinthee - Shyambazar - Esplanade",
            "stops": [
                ("Sodepur", 0.0),
                ("Kamarhati", 3.4),
                ("Dunlop", 6.7),
                ("Bonhooghly", 7.5),
                ("Tobin Road", 9.3),
                ("Sinthee", 10.0),
                ("Chiriamore", 11.6),
                ("Shyambazar", 13.6),
                ("Maniktala", 15.2),
                ("Sealdah", 17.8),
                ("Esplanade", 20.1),
            ],
        },
        "215A": {
            "label": "Sector V - College More - Wipro More - Karunamoyee - Salt Lake - Howrah Station",
            "stops": [
                ("Sector V", 0.0),
                ("College More", 0.8),
                ("Techno More", 1.5),
                ("Wipro More", 2.1),
                ("Karunamoyee", 3.1),
                ("Salt Lake Tank 9", 4.6),
                ("Salt Lake Tank 7", 6.0),
                ("Howrah Station", 14.5),
            ],
        },
        "230": {
            "label": "Kamarhati - Dunlop - Sinthee - Shyambazar - Sealdah - Rabindra Sadan - Alipore Zoo",
            "stops": [
                ("Kamarhati", 0.0),
                ("Dunlop", 3.3),
                ("Bonhooghly", 4.1),
                ("Tobin Road", 5.9),
                ("Sinthee", 6.6),
                ("Chiriamore", 8.2),
                ("Shyambazar", 10.2),
                ("Khanna", 11.2),
                ("Sealdah", 14.4),
                ("Moulali", 15.3),
                ("Rabindra Sadan", 18.8),
                ("Alipore Zoo", 21.5),
            ],
        },
        "234": {
            "label": "Belghoria - Dunlop - Sinthee - Shyambazar - Sealdah - Gariahat - Golf Green",
            "stops": [
                ("Belghoria", 0.0),
                ("Dunlop", 2.4),
                ("Bonhooghly", 3.2),
                ("Tobin Road", 5.0),
                ("Sinthee", 5.7),
                ("Chiriamore", 7.3),
                ("Shyambazar", 9.3),
                ("Khanna", 10.3),
                ("Sealdah", 13.5),
                ("Moulali", 14.4),
                ("Gariahat", 20.6),
                ("Jadavpur", 23.1),
                ("Golf Green", 24.8),
            ],
        },
        "260": {
            "label": "Alambazar - Dunlop - Sinthee - Shyambazar - Khanna - Sealdah - Esplanade",
            "stops": [
                ("Alambazar", 0.0),
                ("Dunlop", 1.8),
                ("Bonhooghly", 2.6),
                ("Tobin Road", 4.4),
                ("Sinthee", 5.1),
                ("Chiriamore", 6.7),
                ("Shyambazar", 8.7),
                ("Khanna", 9.7),
                ("Sealdah", 12.9),
                ("Esplanade", 15.2),
            ],
        },
        "Nagerbazar-Dankuni": {
            "label": "Nagerbazar - Airport Gate 1 - Belghoria - Dunlop - Dakshineswar - Bally Halt - Dankuni",
            "stops": [
                ("Nagerbazar", 0.0),
                ("Airport Gate 1", 3.6),
                ("Belghoria", 8.2),
                ("Dunlop", 10.4),
                ("Dakshineswar", 12.5),
                ("Bally Halt", 14.2),
                ("Dankuni", 19.6),
            ],
        },
        "KB16": {
            "label": "Shapoorji - New Town - Sector V - College More - Wipro More - Ultadanga - Shyambazar - Lake Town",
            "stops": [
                ("Shapoorji", 0.0),
                ("New Town", 4.5),
                ("Sector V", 8.8),
                ("College More", 9.6),
                ("Wipro More", 10.9),
                ("Karunamoyee", 11.9),
                ("Central Park", 13.1),
                ("Hudco More", 15.0),
                ("Ultadanga", 16.3),
                ("Khanna", 19.2),
                ("Shyambazar", 20.2),
                ("Belgachia", 21.8),
                ("Lake Town", 24.4),
            ],
        },
        "KB22": {
            "label": "Shapoorji - New Town - Sector V - College More - Wipro More - Ultadanga - Khanna - New Alipore",
            "stops": [
                ("Shapoorji", 0.0),
                ("New Town", 4.2),
                ("Sector V", 8.5),
                ("College More", 9.3),
                ("Techno More", 10.0),
                ("Wipro More", 10.6),
                ("Karunamoyee", 11.6),
                ("Ultadanga", 14.7),
                ("Khanna", 17.6),
                ("Sealdah", 20.8),
                ("New Alipore", 28.4),
            ],
        },
    }

    buses = [
        {"bus_id": "32A-1", "route": "32A", "stop_idx": 4, "base_kmph": 17.5, "curr_kmph": 16.0, "pings": 2, "rejected": 0, "trust": 86, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "32A-2", "route": "32A", "stop_idx": 1, "base_kmph": 18.0, "curr_kmph": 18.5, "pings": 2, "rejected": 0, "trust": 88, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "201-1", "route": "201", "stop_idx": 0, "base_kmph": 18.0, "curr_kmph": 14.5, "pings": 2, "rejected": 0, "trust": 82, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "201-2", "route": "201", "stop_idx": 1, "base_kmph": 18.5, "curr_kmph": 18.5, "pings": 0, "rejected": 0, "trust": 52, "status": "HISTORICAL_FALLBACK", "last_ts": now},
        {"bus_id": "206-1", "route": "206", "stop_idx": 2, "base_kmph": 18.5, "curr_kmph": 19.0, "pings": 2, "rejected": 0, "trust": 82, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "214-1", "route": "214", "stop_idx": 11, "base_kmph": 17.0, "curr_kmph": 17.0, "pings": 1, "rejected": 0, "trust": 60, "status": "UNVERIFIED_PING", "last_ts": now},
        {"bus_id": "214-2", "route": "214", "stop_idx": 8, "base_kmph": 17.5, "curr_kmph": 17.5, "pings": 2, "rejected": 0, "trust": 82, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "214A-1", "route": "214A", "stop_idx": 1, "base_kmph": 17.5, "curr_kmph": 16.5, "pings": 2, "rejected": 0, "trust": 80, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "215A-1", "route": "215A", "stop_idx": 1, "base_kmph": 19.0, "curr_kmph": 20.0, "pings": 2, "rejected": 0, "trust": 85, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "230-1", "route": "230", "stop_idx": 1, "base_kmph": 18.0, "curr_kmph": 18.0, "pings": 2, "rejected": 0, "trust": 81, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "234-1", "route": "234", "stop_idx": 1, "base_kmph": 18.5, "curr_kmph": 19.5, "pings": 2, "rejected": 0, "trust": 83, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "260-1", "route": "260", "stop_idx": 1, "base_kmph": 17.5, "curr_kmph": 17.0, "pings": 1, "rejected": 0, "trust": 60, "status": "UNVERIFIED_PING", "last_ts": now},
        {"bus_id": "ND-1", "route": "Nagerbazar-Dankuni", "stop_idx": 0, "base_kmph": 22.0, "curr_kmph": 23.0, "pings": 2, "rejected": 0, "trust": 86, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "KB16-1", "route": "KB16", "stop_idx": 2, "base_kmph": 19.5, "curr_kmph": 18.5, "pings": 2, "rejected": 0, "trust": 84, "status": "VERIFIED_LIVE", "last_ts": now},
        {"bus_id": "KB22-1", "route": "KB22", "stop_idx": 2, "base_kmph": 19.0, "curr_kmph": 20.5, "pings": 2, "rejected": 0, "trust": 87, "status": "VERIFIED_LIVE", "last_ts": now},
    ]
    return routes, buses


def build_stop_coordinates(routes):
    coords = dict(ANCHOR_COORDS)
    for rdata in routes.values():
        stops = rdata["stops"]
        known = [(i, name, coords[name]) for i, (name, _) in enumerate(stops) if name in coords]
        if len(known) < 2:
            for name, _ in stops:
                coords.setdefault(name, (22.5839, 88.4234))
            continue

        for idx_k in range(len(known) - 1):
            i0, _, (lat0, lon0) = known[idx_k]
            i1, _, (lat1, lon1) = known[idx_k + 1]
            span = max(1, i1 - i0)
            for step in range(i0 + 1, i1):
                name = stops[step][0]
                if name not in coords:
                    frac = (step - i0) / span
                    coords[name] = (lat0 + frac * (lat1 - lat0), lon0 + frac * (lon1 - lon0))

        first_i, _, (f_lat, f_lon) = known[0]
        for step in range(0, first_i):
            name = stops[step][0]
            coords.setdefault(name, (f_lat + 0.002 * (first_i - step), f_lon - 0.001 * (first_i - step)))

        last_i, _, (l_lat, l_lon) = known[-1]
        for step in range(last_i + 1, len(stops)):
            name = stops[step][0]
            coords.setdefault(name, (l_lat - 0.003 * (step - last_i), l_lon + 0.003 * (step - last_i)))

    return coords


def interpolated_lat_lon(stops, km_pos, coords):
    if not stops:
        return 22.5839, 88.4234
    if km_pos <= stops[0][1]:
        return coords.get(stops[0][0], (22.5839, 88.4234))
    if km_pos >= stops[-1][1]:
        return coords.get(stops[-1][0], (22.5839, 88.4234))

    for i in range(len(stops) - 1):
        name0, km0 = stops[i]
        name1, km1 = stops[i + 1]
        if km0 <= km_pos <= km1:
            span = max(1e-6, km1 - km0)
            frac = (km_pos - km0) / span
            lat0, lon0 = coords.get(name0, (22.5839, 88.4234))
            lat1, lon1 = coords.get(name1, (22.5839, 88.4234))
            return lat0 + frac * (lat1 - lat0), lon0 + frac * (lon1 - lon0)

    return coords.get(stops[-1][0], (22.5839, 88.4234))


def routes_to_csv(routes):
    rows = []
    for code, rdata in routes.items():
        for idx, (stop_name, dist_km) in enumerate(rdata["stops"]):
            rows.append({
                "route_code": code,
                "corridor_label": rdata["label"],
                "stop_order": idx,
                "stop_name": stop_name,
                "distance_km": dist_km,
            })
    return pd.DataFrame(rows).to_csv(index=False).encode("utf-8")


def import_routes_from_csv(df):
    required = {"route_code", "stop_name", "distance_km"}
    if not required.issubset(set(df.columns)):
        return False, "CSV must include columns: route_code, stop_name, distance_km"

    imported = {}
    for _, row in df.iterrows():
        code = str(row["route_code"]).strip()
        stop_name = str(row["stop_name"]).strip()
        if not code or not stop_name:
            continue
        dist_km = float(row["distance_km"])
        label = str(row["corridor_label"]).strip() if "corridor_label" in df.columns and pd.notna(row["corridor_label"]) else f"Route {code}"
        if code not in imported:
            imported[code] = {"label": label, "stops": []}
        imported[code]["stops"].append((stop_name, dist_km))

    if not imported:
        return False, "No valid rows found in CSV."

    for code in imported:
        imported[code]["stops"].sort(key=lambda item: item[1])

    now = time.time()
    st.session_state.routes = imported
    st.session_state.buses = [
        {
            "bus_id": f"{code}-1",
            "route": code,
            "stop_idx": 0,
            "base_kmph": 18.0,
            "curr_kmph": 18.0,
            "pings": 0,
            "rejected": 0,
            "trust": 52,
            "status": "HISTORICAL_FALLBACK",
            "last_ts": now,
        }
        for code in imported
    ]
    return True, f"Loaded {len(imported)} routes from CSV."


if "routes" not in st.session_state or "buses" not in st.session_state:
    st.session_state.routes, st.session_state.buses = seed_network()

stop_coords = build_stop_coordinates(st.session_state.routes)


def effective_speed(bus):
    if bus["status"] == "HISTORICAL_FALLBACK" or bus["pings"] == 0:
        return bus["base_kmph"]
    return bus["curr_kmph"]


def human_status(status_code):
    mapping = {
        "VERIFIED_LIVE": "Live & Confirmed",
        "UNVERIFIED_PING": "1 Report (Checking)",
        "HISTORICAL_FALLBACK": "No Live Riders (Using Past Average)",
    }
    return mapping.get(status_code, status_code)


def current_km_along_route(route_stops, bus, now_ts=None, sim_speed=1.0):
    if now_ts is None:
        now_ts = time.time()
    max_km = route_stops[-1][1]
    safe_idx = min(max(0, bus["stop_idx"]), len(route_stops) - 1)
    base_km = route_stops[safe_idx][1]
    elapsed_hours = max(0.0, (now_ts - bus.get("last_ts", now_ts)) / 3600.0) * sim_speed
    spd = max(1.0, effective_speed(bus))
    return min(max_km, base_km + elapsed_hours * spd)


def nearest_stop_index(route_stops, km_pos):
    best_i = 0
    best_diff = abs(route_stops[0][1] - km_pos)
    for i, (_, dist_km) in enumerate(route_stops):
        diff = abs(dist_km - km_pos)
        if diff <= best_diff:
            best_diff = diff
            best_i = i
    return best_i


def find_bidirectional_routes(routes, origin, dest):
    if origin == dest:
        return []
    matches = []
    for code, rdata in routes.items():
        names = [s[0] for s in rdata["stops"]]
        if origin in names and dest in names:
            o_i, d_i = names.index(origin), names.index(dest)
            direction = "Forward" if o_i < d_i else "Return"
            matches.append((code, o_i, d_i, direction))
    return matches


def find_transfer_routes(routes, origin, dest):
    transfers = []
    for r1, d1 in routes.items():
        n1 = [s[0] for s in d1["stops"]]
        if origin not in n1:
            continue
        o1_i = n1.index(origin)
        for r2, d2 in routes.items():
            if r1 == r2:
                continue
            n2 = [s[0] for s in d2["stops"]]
            if dest not in n2:
                continue
            d2_i = n2.index(dest)
            cands1 = n1[o1_i + 1 :] if o1_i < len(n1) - 1 else list(reversed(n1[:o1_i]))
            cands2 = n2[:d2_i] if d2_i > 0 else list(reversed(n2[d2_i + 1 :]))
            for hub in set(cands1).intersection(cands2):
                h1_i = n1.index(hub)
                h2_i = n2.index(hub)
                km1 = abs(d1["stops"][h1_i][1] - d1["stops"][o1_i][1])
                km2 = abs(d2["stops"][d2_i][1] - d2["stops"][h2_i][1])
                transfers.append((r1, hub, r2, km1, km2))
    return transfers


def corridor_map_df(routes, buses, coords, origin, dest, route_filter=None, now_ts=None, sim_speed=1.0):
    if now_ts is None:
        now_ts = time.time()
    rows = []

    for label, stop_name in [(f"Pickup: {origin}", origin), (f"Drop: {dest}", dest)]:
        lat, lon = coords.get(stop_name, (22.5839, 88.4234))
        rows.append({
            "entity": label,
            "route": "Corridor Endpoint",
            "near_stop": stop_name,
            "pos_km": None,
            "lat": round(lat, 5),
            "lon": round(lon, 5),
        })

    for b in buses:
        if route_filter and b["route"] not in route_filter:
            continue
        stops = routes[b["route"]]["stops"]
        pos_km = current_km_along_route(stops, b, now_ts, sim_speed=sim_speed)
        near_i = nearest_stop_index(stops, pos_km)
        stop_name = stops[near_i][0]
        lat, lon = interpolated_lat_lon(stops, pos_km, coords)
        rows.append({
            "entity": f"Bus {b['bus_id']}",
            "route": b["route"],
            "near_stop": stop_name,
            "pos_km": round(pos_km, 2),
            "lat": round(lat, 5),
            "lon": round(lon, 5),
        })

    return pd.DataFrame(rows)


def apply_ping(bus, stop_count, stop_idx, speed_kmph, off_corridor):
    if stop_idx < 0 or stop_idx >= stop_count:
        bus["rejected"] += 1
        return False, "Rejected: Invalid stop index."
    if off_corridor:
        bus["rejected"] += 1
        bus["trust"] = max(10, bus["trust"] - 10)
        return False, "Rejected: Off-corridor ping."
    if speed_kmph <= 0.5:
        bus["rejected"] += 1
        bus["trust"] = max(10, bus["trust"] - 5)
        return False, f"Rejected: Stationary speed ({speed_kmph:.1f} km/h)."

    bus["stop_idx"] = stop_idx
    bus["curr_kmph"] = speed_kmph
    bus["last_ts"] = time.time()
    bus["pings"] += 1
    bus["trust"] = min(99, bus["trust"] + 10)
    bus["status"] = "VERIFIED_LIVE" if bus["pings"] >= 2 else "UNVERIFIED_PING"
    return True, f"Accepted ping -> {human_status(bus['status'])} (Trust: {bus['trust']}%)"


st.title("Smart Transit Tracker — Kolkata Corridor Simulator")
st.caption("Search-Aligned Corridor View, Bidirectional Search & Missed-Bus Follow-Up")

all_stops = sorted({name for r in st.session_state.routes.values() for name, _ in r["stops"]})

tab_search, tab_ping, tab_crowd, tab_fleet = st.tabs([
    "Route Search & Map",
    "Submit Ping",
    "Crowd-Add / CSV",
    "Live Fleet & Demo Controls",
])

with tab_search:
    now_ts = time.time()
    c1, c2, c3 = st.columns([2, 2, 1])
    origin = c1.selectbox("Pickup Location (Origin)", all_stops, index=all_stops.index("Ananya") if "Ananya" in all_stops else 0)
    dest = c2.selectbox("Drop Location (Destination)", all_stops, index=all_stops.index("Dunlop") if "Dunlop" in all_stops else 0)
    sim_speed = float(c3.selectbox("Demo Speed", [1, 10, 30], index=2, format_func=lambda x: f"{x}x"))

    opt_col1, opt_col2 = st.columns(2)
    auto_tick = opt_col1.checkbox("Auto-refresh live clock every 20 seconds", value=False)
    view_live_map = opt_col2.checkbox("View live", value=False)

    matches = find_bidirectional_routes(st.session_state.routes, origin, dest)
    active_routes_for_map = {code for code, _, _, _ in matches}

    if matches:
        route_summary = ", ".join(f"{code} ({direction})" for code, _, _, direction in matches)
        st.success(f"**Available Bus Routes ({origin} -> {dest}):** {route_summary}")

        all_approaching = []
        by_route_approaching = {}
        by_route_passed = {}

        for code, o_i, d_i, direction in matches:
            rdata = st.session_state.routes[code]
            stops = rdata["stops"]
            origin_km = stops[o_i][1]
            dest_km = stops[d_i][1]
            ride_km = abs(dest_km - origin_km)
            is_forward = o_i < d_i

            key = f"{code}_{direction}"
            by_route_approaching[key] = []
            by_route_passed[key] = []

            for b in [bus for bus in st.session_state.buses if bus["route"] == code]:
                spd = effective_speed(b)
                pos_km = current_km_along_route(stops, b, now_ts, sim_speed=sim_speed)
                near_stop = stops[nearest_stop_index(stops, pos_km)][0]
                ride_eta = 999.0 if spd <= 1.0 else (ride_km / spd) * 60.0

                if is_forward:
                    approaching = pos_km <= origin_km + 0.05
                    dist_to_pickup = max(0.0, origin_km - pos_km)
                    past_km = max(0.0, pos_km - origin_km)
                else:
                    approaching = pos_km >= origin_km - 0.05
                    dist_to_pickup = max(0.0, pos_km - origin_km)
                    past_km = max(0.0, origin_km - pos_km)

                if approaching:
                    eta_to_pickup = 999.0 if spd <= 1.0 else (dist_to_pickup / spd) * 60.0
                    entry = {
                        "bus_id": b["bus_id"],
                        "route": code,
                        "direction": direction,
                        "near_stop": near_stop,
                        "pos_km": pos_km,
                        "dist_km": dist_to_pickup,
                        "eta_min": eta_to_pickup,
                        "ride_eta": ride_eta,
                        "ride_km": ride_km,
                        "speed": spd,
                        "trust": b["trust"],
                        "status": human_status(b["status"]),
                    }
                    all_approaching.append(entry)
                    by_route_approaching[key].append(entry)
                else:
                    by_route_passed[key].append({
                        "bus_id": b["bus_id"],
                        "route": code,
                        "direction": direction,
                        "near_stop": near_stop,
                        "past_km": past_km,
                    })

            by_route_approaching[key].sort(key=lambda x: x["eta_min"])

        all_approaching.sort(key=lambda x: x["eta_min"])

        if all_approaching:
            first_bus = all_approaching[0]
            m1, m2, m3 = st.columns(3)
            m1.metric("Earliest Bus to Pickup", f"{first_bus['bus_id']} (Route {first_bus['route']})")
            m2.metric("Distance & Time Away", f"{first_bus['eta_min']:.1f} min", f"{first_bus['dist_km']:.2f} km from {origin}")
            m3.metric("Drop Ride Time", f"{first_bus['ride_eta']:.1f} min", f"{first_bus['ride_km']:.1f} km to {dest}")

        st.subheader(f"Availability by Route ({origin} -> {dest})")
        for code, o_i, d_i, direction in matches:
            rdata = st.session_state.routes[code]
            key = f"{code}_{direction}"
            app_list = by_route_approaching[key]
            passed_list = by_route_passed[key]

            st.markdown(f"### Route {code} [{direction}] — {rdata['label']}")
            if app_list:
                for idx_b, item in enumerate(app_list):
                    tag = "Next Bus" if idx_b == 0 else "Following Bus (if you miss the earlier one)"
                    st.write(
                        f"- **{tag}: Bus {item['bus_id']}** (Route **{code}**, {direction}) | Near **{item['near_stop']}** (`{item['pos_km']:.2f} km`) | "
                        f"**`{item['dist_km']:.2f} km`** & **`{item['eta_min']:.1f} min`** away from {origin} | "
                        f"Trip to {dest}: `{item['ride_eta']:.1f} min` (`{item['ride_km']:.1f} km`)"
                    )
            else:
                st.warning(f"No {code} ({direction}) bus currently approaching {origin}.")

            if passed_list:
                for p in passed_list:
                    st.caption(
                        f"Already passed {origin} on {p['direction']} run: Bus {p['bus_id']} is near {p['near_stop']} "
                        f"(`{p['past_km']:.2f} km` past {origin})."
                    )

        if len(all_approaching) >= 2:
            st.info(
                f"**If you miss {all_approaching[0]['bus_id']}:** Next available bus is "
                f"**{all_approaching[1]['bus_id']}** (Route **{all_approaching[1]['route']}**, {all_approaching[1]['direction']}), "
                f"**`{all_approaching[1]['dist_km']:.2f} km`** and **`{all_approaching[1]['eta_min']:.1f} min`** away from {origin}."
            )
    else:
        transfers = find_transfer_routes(st.session_state.routes, origin, dest)
        if transfers:
            st.subheader("Suggested 1-Transfer Corridor Options")
            for r1, hub, r2, km1, km2 in transfers:
                active_routes_for_map.update([r1, r2])
                st.write(
                    f"- Take **Route {r1}** ({origin} -> **{hub}**, `{km1:.1f} km`), "
                    f"then switch to **Route {r2}** (**{hub}** -> {dest}, `{km2:.1f} km`)."
                )
        else:
            st.info(f"No direct or 1-transfer path found for {origin} -> {dest}. Use 'Crowd-Add / CSV' to add it live.")

    if view_live_map:
        st.subheader(f"Live Corridor Map ({origin} -> {dest})")
        map_df = corridor_map_df(
            st.session_state.routes,
            st.session_state.buses,
            stop_coords,
            origin=origin,
            dest=dest,
            route_filter=active_routes_for_map if active_routes_for_map else None,
            now_ts=now_ts,
            sim_speed=sim_speed,
        )
        if not map_df.empty:
            st.map(map_df, latitude="lat", longitude="lon", size=120)
            st.dataframe(map_df[["entity", "route", "near_stop", "pos_km", "lat", "lon"]], use_container_width=True)

    if auto_tick:
        time.sleep(20)
        st.rerun()

with tab_ping:
    bus_ids = [b["bus_id"] for b in st.session_state.buses]
    selected_bus_id = st.selectbox("Select Bus", bus_ids)
    bus = next(b for b in st.session_state.buses if b["bus_id"] == selected_bus_id)
    r_stops = st.session_state.routes[bus["route"]]["stops"]

    stop_idx = st.selectbox(
        "Reported Stop",
        range(len(r_stops)),
        format_func=lambda i: f"[{i}] {r_stops[i][0]} ({r_stops[i][1]:.1f} km)",
    )
    spd_val = st.number_input("Reported Speed (km/h)", min_value=0.0, max_value=90.0, value=18.0, step=0.5)
    off_corr = st.checkbox("Simulate Off-Corridor / Spoofed Ping")

    if st.button("Submit Ping"):
        ok, msg = apply_ping(bus, len(r_stops), stop_idx, spd_val, off_corr)
        (st.success if ok else st.error)(msg)

with tab_crowd:
    st.subheader("Add New Stop or New Route Live")
    existing_codes = list(st.session_state.routes.keys())
    route_choice = st.selectbox("Select Route or Create New", existing_codes + ["+ New Route"])

    if route_choice == "+ New Route":
        new_code = st.text_input("New Route Number / Code (e.g., 219, 235, S12)").strip()
        new_label = st.text_input("Corridor Description").strip()
    else:
        new_code = route_choice
        new_label = st.session_state.routes[route_choice]["label"]

    new_stop = st.text_input("Stop Name").strip()
    new_dist = st.number_input("Distance from Route Start (km)", min_value=0.0, max_value=120.0, value=5.0, step=0.5)

    if st.button("Save Stop / Route"):
        if new_code and new_stop:
            if new_code not in st.session_state.routes:
                st.session_state.routes[new_code] = {
                    "label": new_label if new_label else f"Route {new_code}",
                    "stops": [],
                }
                st.session_state.buses.append({
                    "bus_id": f"{new_code}-1",
                    "route": new_code,
                    "stop_idx": 0,
                    "base_kmph": 18.0,
                    "curr_kmph": 18.0,
                    "pings": 0,
                    "rejected": 0,
                    "trust": 52,
                    "status": "HISTORICAL_FALLBACK",
                    "last_ts": time.time(),
                })
            st.session_state.routes[new_code]["stops"].append((new_stop, float(new_dist)))
            st.session_state.routes[new_code]["stops"].sort(key=lambda item: item[1])
            st.success(f"Added '{new_stop}' ({new_dist:.1f} km) to Route {new_code}.")
            st.rerun()
        else:
            st.error("Please enter both a route code and a stop name.")

    st.divider()
    st.subheader("Export or Upload Routes CSV")
    st.download_button(
        label="Download Current Routes as CSV",
        data=routes_to_csv(st.session_state.routes),
        file_name="kolkata_routes.csv",
        mime="text/csv",
    )
    uploaded_csv = st.file_uploader("Upload CSV (columns: route_code, stop_name, distance_km)", type=["csv"])
    if uploaded_csv is not None and st.button("Load Uploaded CSV"):
        ok, msg = import_routes_from_csv(pd.read_csv(uploaded_csv))
        (st.success if ok else st.error)(msg)
        if ok:
            st.rerun()

with tab_fleet:
    st.subheader("Demo Controls")
    st.caption("Use these buttons to test how the tracker behaves during traffic movement, zero live riders, or a fresh start.")

    col_a, col_b, col_c = st.columns(3)
    if col_a.button("Move All Buses Forward 1 Stop"):
        now_adv = time.time()
        for b in st.session_state.buses:
            max_idx = len(st.session_state.routes[b["route"]]["stops"]) - 1
            if b["stop_idx"] < max_idx:
                b["stop_idx"] += 1
                b["last_ts"] = now_adv
        st.success("Moved eligible buses forward by 1 stop.")

    if col_b.button("Test No-Rider Mode (Use Past Averages)"):
        for b in st.session_state.buses:
            b["pings"] = 0
            b["curr_kmph"] = b["base_kmph"]
            b["trust"] = 52
            b["status"] = "HISTORICAL_FALLBACK"
        st.warning("Switched all buses to past-average fallback mode.")

    if col_c.button("Restart Demo From Start"):
        st.session_state.routes, st.session_state.buses = seed_network()
        st.success("Reset all buses and routes to starting positions.")

    st.divider()
    st.subheader("Current Bus Status (Easy View)")
    now_fleet = time.time()
    friendly_rows = []
    for b in st.session_state.buses:
        stops = st.session_state.routes[b["route"]]["stops"]
        pos_km = current_km_along_route(stops, b, now_fleet)
        near_stop = stops[nearest_stop_index(stops, pos_km)][0]
        friendly_rows.append({
            "Bus": b["bus_id"],
            "Route": b["route"],
            "Current Stop": near_stop,
            "Speed (km/h)": round(effective_speed(b), 1),
            "Valid Reports": b["pings"],
            "Blocked Reports": b["rejected"],
            "Reliability (%)": b["trust"],
            "Tracking Mode": human_status(b["status"]),
        })

    st.dataframe(pd.DataFrame(friendly_rows), use_container_width=True)

    with st.expander("How to read this table"):
        st.write(
            "- **Current Stop:** The stop closest to where the bus is right now.\n"
            "- **Valid Reports vs. Blocked Reports:** Accepted rider/driver pings vs. fake/off-route/backward pings blocked by validation.\n"
            "- **Reliability (%):** Confidence score based on consistent valid reports.\n"
            "- **Tracking Mode:** **Live & Confirmed** (2+ valid reports), **1 Report (Checking)**, or **No Live Riders (Using Past Average)**."
        )
