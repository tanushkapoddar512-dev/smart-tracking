import pandas as pd
import streamlit as st

st.set_page_config(page_title="West Bengal Smart Transit Tracker", layout="wide")

# Approximate (lat, lon) coordinates for key Kolkata / North 24 Parganas / South corridor stops
STOP_COORDS = {
    "Dunlop": (22.6538, 88.3786),
    "Belghoria": (22.6579, 88.3847),
    "Baranagar": (22.6416, 88.3688),
    "Sinthee More": (22.6345, 88.3775),
    "Nagerbazar": (22.6258, 88.4046),
    "Shyambazar": (22.6014, 88.3702),
    "Ultadanga": (22.5914, 88.3964),
    "Karunamoyee": (22.5839, 88.4234),
    "Sector V": (22.5697, 88.4331),
    "Esplanade": (22.5667, 88.3522),
    "Babughat": (22.5724, 88.3426),
    "Howrah Station": (22.5839, 88.3426),
    "Kamarhati": (22.6711, 88.3746),
    "Alipore Zoo": (22.5364, 88.3324),
    "Golf Green": (22.4981, 88.3665),
}


def seed_network():
    # Stop tuples: (stop_name, distance_from_start_km)
    routes = {
        "201": {
            "label": "Belghoria / Dunlop - Shyambazar - Ultadanga - Karunamoyee - Sector V",
            "stops": [
                ("Belghoria", 0.0),
                ("Dunlop", 2.4),
                ("Sinthee More", 4.6),
                ("Shyambazar", 7.8),
                ("Ultadanga", 11.4),
                ("Karunamoyee", 15.5),
                ("Sector V", 18.8),
            ],
        },
        "32A": {
            "label": "Dunlop - Belghoria - Baranagar - Ultadanga - Karunamoyee - Sector V",
            "stops": [
                ("Dunlop", 0.0),
                ("Belghoria", 3.1),
                ("Baranagar", 5.8),
                ("Ultadanga", 12.6),
                ("Karunamoyee", 16.9),
                ("Sector V", 20.1),
            ],
        },
        "214": {
            "label": "Dunlop - Sinthee More - Shyambazar - Esplanade - Babughat",
            "stops": [
                ("Dunlop", 0.0),
                ("Sinthee More", 2.2),
                ("Shyambazar", 5.4),
                ("Esplanade", 11.2),
                ("Babughat", 13.0),
            ],
        },
        "215A": {
            "label": "Sector V - Karunamoyee - Ultadanga - Shyambazar - Howrah Station",
            "stops": [
                ("Sector V", 0.0),
                ("Karunamoyee", 3.3),
                ("Ultadanga", 7.4),
                ("Shyambazar", 11.0),
                ("Howrah Station", 16.8),
            ],
        },
        "230": {
            "label": "Kamarhati - Dunlop - Sinthee More - Shyambazar - Esplanade - Alipore Zoo",
            "stops": [
                ("Kamarhati", 0.0),
                ("Dunlop", 3.5),
                ("Sinthee More", 5.7),
                ("Shyambazar", 8.9),
                ("Esplanade", 14.7),
                ("Alipore Zoo", 20.4),
            ],
        },
        "234": {
            "label": "Belghoria - Nagerbazar - Ultadanga - Karunamoyee - Golf Green",
            "stops": [
                ("Belghoria", 0.0),
                ("Nagerbazar", 5.2),
                ("Ultadanga", 10.1),
                ("Karunamoyee", 14.2),
                ("Golf Green", 24.5),
            ],
        },
    }

    buses = [
        {"bus_id": "201-A", "route": "201", "stop_idx": 1, "base_kmph": 18.0, "curr_kmph": 14.0, "pings": 2, "rejected": 0, "trust": 82, "status": "VERIFIED_LIVE"},
        {"bus_id": "32A-B", "route": "32A", "stop_idx": 2, "base_kmph": 20.0, "curr_kmph": 21.0, "pings": 2, "rejected": 0, "trust": 86, "status": "VERIFIED_LIVE"},
        {"bus_id": "214-C", "route": "214", "stop_idx": 1, "base_kmph": 17.5, "curr_kmph": 10.5, "pings": 1, "rejected": 0, "trust": 58, "status": "UNVERIFIED_PING"},
        {"bus_id": "215A-D", "route": "215A", "stop_idx": 2, "base_kmph": 19.0, "curr_kmph": 19.0, "pings": 2, "rejected": 0, "trust": 84, "status": "VERIFIED_LIVE"},
        {"bus_id": "230-E", "route": "230", "stop_idx": 1, "base_kmph": 18.5, "curr_kmph": 18.5, "pings": 0, "rejected": 0, "trust": 52, "status": "HISTORICAL_FALLBACK"},
        {"bus_id": "234-F", "route": "234", "stop_idx": 1, "base_kmph": 21.0, "curr_kmph": 20.0, "pings": 2, "rejected": 0, "trust": 80, "status": "VERIFIED_LIVE"},
    ]
    return routes, buses


if "routes" not in st.session_state or "buses" not in st.session_state:
    st.session_state.routes, st.session_state.buses = seed_network()


def effective_speed(bus):
    if bus["status"] == "HISTORICAL_FALLBACK" or bus["pings"] == 0:
        return bus["base_kmph"]
    return bus["curr_kmph"]


def eta_minutes(route_stops, bus, dest_idx):
    if bus["stop_idx"] > dest_idx:
        return None
    if bus["stop_idx"] == dest_idx:
        return 0.5
    dist = abs(route_stops[dest_idx][1] - route_stops[bus["stop_idx"]][1])
    spd = effective_speed(bus)
    return 999.0 if spd <= 1.0 else (dist / spd) * 60.0


def find_direct_routes(routes, origin, dest):
    matches = []
    for code, rdata in routes.items():
        names = [s[0] for s in rdata["stops"]]
        if origin in names and dest in names:
            o_i, d_i = names.index(origin), names.index(dest)
            if o_i < d_i:
                matches.append((code, o_i, d_i))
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
            for hub in set(n1[o1_i + 1 :]).intersection(n2[:d2_i]):
                h1_i = n1.index(hub)
                h2_i = n2.index(hub)
                km1 = d1["stops"][h1_i][1] - d1["stops"][o1_i][1]
                km2 = d2["stops"][d2_i][1] - d2["stops"][h2_i][1]
                transfers.append((r1, hub, r2, km1, km2))
    return transfers


def bus_map_df(routes, buses, route_filter=None):
    rows = []
    for b in buses:
        if route_filter and b["route"] not in route_filter:
            continue
        stops = routes[b["route"]]["stops"]
        stop_name = stops[b["stop_idx"]][0]
        lat, lon = STOP_COORDS.get(stop_name, (22.5726, 88.3639))
        rows.append({
            "bus_id": b["bus_id"],
            "route": b["route"],
            "near_stop": stop_name,
            "lat": lat,
            "lon": lon,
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
    if stop_idx < bus["stop_idx"]:
        bus["rejected"] += 1
        return False, "Rejected: Stop is behind current bus position."

    bus["stop_idx"] = stop_idx
    bus["curr_kmph"] = speed_kmph
    bus["pings"] += 1
    bus["trust"] = min(99, bus["trust"] + 10)
    bus["status"] = "VERIFIED_LIVE" if bus["pings"] >= 2 else "UNVERIFIED_PING"
    return True, f"Accepted ping -> {bus['status']} (Trust: {bus['trust']}%)"


st.title("Smart Transit Tracker — West Bengal Corridor Simulator")
st.caption("Routes: 201, 32A, 214, 215A, 230, 234 | Any Stop Search, Anti-Spoofing & Simulated Bus Map")

all_stops = sorted(STOP_COORDS.keys())

tab_search, tab_ping, tab_fleet = st.tabs(["Route Search & Live Map", "Submit Ping", "Fleet & Zero-Rider Mode"])

with tab_search:
    c1, c2 = st.columns(2)
    origin = c1.selectbox("From (Origin)", all_stops, index=all_stops.index("Dunlop"))
    dest = c2.selectbox("To (Destination)", all_stops, index=all_stops.index("Esplanade"))

    direct = find_direct_routes(st.session_state.routes, origin, dest)
    active_routes_for_map = {code for code, _, _ in direct}

    if direct:
        st.subheader("Direct Bus Routes")
        for code, o_i, d_i in direct:
            rdata = st.session_state.routes[code]
            seg_km = rdata["stops"][d_i][1] - rdata["stops"][o_i][1]
            st.markdown(f"**Route {code}** ({rdata['label']}) — **{seg_km:.1f} km**")
            route_buses = [b for b in st.session_state.buses if b["route"] == code]
            if sum(b["pings"] for b in route_buses) == 0:
                st.warning(f"Route {code}: 0 verified pings — using historical baseline speed.")
            for b in route_buses:
                eta = eta_minutes(rdata["stops"], b, d_i)
                if eta is not None:
                    near = rdata["stops"][b["stop_idx"]][0]
                    st.write(
                        f"- **Bus {b['bus_id']}** | Near: **{near}** | "
                        f"Speed: `{effective_speed(b):.1f} km/h` | ETA to {dest}: **`{eta:.1f} min`** | "
                        f"Trust: `{b['trust']}%` (`{b['status']}`)"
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
            st.info(f"No direct or 1-transfer path found for {origin} -> {dest} in the current dataset.")

    st.subheader("Bus Positions Map (Simulated Corridor Coordinates)")
    map_df = bus_map_df(
        st.session_state.routes,
        st.session_state.buses,
        route_filter=active_routes_for_map if active_routes_for_map else None,
    )
    if not map_df.empty:
        st.map(map_df, latitude="lat", longitude="lon", size=120)
        st.dataframe(map_df[["bus_id", "route", "near_stop", "lat", "lon"]], use_container_width=True)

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

with tab_fleet:
    col_a, col_b, col_c = st.columns(3)
    if col_a.button("Advance Buses 1 Stop"):
        for b in st.session_state.buses:
            max_idx = len(st.session_state.routes[b["route"]]["stops"]) - 1
            if b["stop_idx"] < max_idx:
                b["stop_idx"] += 1
        st.success("Advanced eligible buses by 1 stop.")

    if col_b.button("Simulate 0 Active Riders"):
        for b in st.session_state.buses:
            b["pings"] = 0
            b["curr_kmph"] = b["base_kmph"]
            b["trust"] = 52
            b["status"] = "HISTORICAL_FALLBACK"
        st.warning("Zero-rider fallback mode enabled.")

    if col_c.button("Reset Network"):
        st.session_state.routes, st.session_state.buses = seed_network()
        st.success("Reset to initial routes and buses.")

    st.dataframe(st.session_state.buses, use_container_width=True)
