import streamlit as st

st.set_page_config(page_title="Smart Transit Tracker", layout="wide")


def seed_data():
    routes = {
        "201": {
            "label": "Dunlop - Shyambazar - Esplanade - Sector V",
            "stops": [
                ("Dunlop", 0.0),
                ("Baranagar", 2.2),
                ("Shyambazar", 8.5),
                ("Esplanade", 14.2),
                ("Ultadanga", 18.0),
                ("Karunamoyee", 22.1),
                ("Sector V", 25.4),
            ],
        },
        "32A": {
            "label": "Dunlop - Belghoria - Ultadanga - Sector V",
            "stops": [
                ("Dunlop", 0.0),
                ("Belghoria", 3.1),
                ("Baranagar", 5.8),
                ("Ultadanga", 12.6),
                ("Karunamoyee", 16.9),
                ("Sector V", 20.1),
            ],
        },
    }
    buses = [
        {
            "bus_id": 101,
            "route_code": "201",
            "stop_idx": 1,
            "baseline_speed": 18.0,
            "current_speed": 11.0,
            "verified_pings": 1,
            "rejected_pings": 0,
            "trust_score": 55,
            "status": "UNVERIFIED_PING",
        },
        {
            "bus_id": 102,
            "route_code": "32A",
            "stop_idx": 2,
            "baseline_speed": 21.0,
            "current_speed": 22.0,
            "verified_pings": 2,
            "rejected_pings": 0,
            "trust_score": 85,
            "status": "VERIFIED_LIVE",
        },
        {
            "bus_id": 103,
            "route_code": "201",
            "stop_idx": 3,
            "baseline_speed": 19.0,
            "current_speed": 19.0,
            "verified_pings": 2,
            "rejected_pings": 0,
            "trust_score": 80,
            "status": "VERIFIED_LIVE",
        },
    ]
    return routes, buses


if "routes" not in st.session_state or "buses" not in st.session_state:
    st.session_state.routes, st.session_state.buses = seed_data()


def effective_speed(bus):
    if bus["status"] == "HISTORICAL_FALLBACK" or bus["verified_pings"] == 0:
        return bus["baseline_speed"]
    return bus["current_speed"]


def compute_eta_min(route_stops, bus, dest_idx):
    if bus["stop_idx"] > dest_idx:
        return None
    if bus["stop_idx"] == dest_idx:
        return 0.5
    dist_km = abs(route_stops[dest_idx][1] - route_stops[bus["stop_idx"]][1])
    spd = effective_speed(bus)
    if spd <= 1.0:
        return 999.0
    return (dist_km / spd) * 60.0


def apply_ping(bus, stop_count, stop_idx, speed_kmph, off_corridor):
    # TODO: Customize trust score penalties/bonuses or speed thresholds here
    if stop_idx < 0 or stop_idx >= stop_count:
        bus["rejected_pings"] += 1
        return False, "Rejected: Invalid stop index."
    if off_corridor:
        bus["rejected_pings"] += 1
        bus["trust_score"] = max(10, bus["trust_score"] - 10)
        return False, "Rejected: Off-corridor ping."
    if speed_kmph <= 0.5:
        bus["rejected_pings"] += 1
        bus["trust_score"] = max(10, bus["trust_score"] - 5)
        return False, f"Rejected: Stationary speed ({speed_kmph:.1f} km/h)."
    if stop_idx < bus["stop_idx"]:
        bus["rejected_pings"] += 1
        return False, "Rejected: Reported stop is behind current bus position."

    bus["stop_idx"] = stop_idx
    bus["current_speed"] = speed_kmph
    bus["verified_pings"] += 1
    bus["trust_score"] = min(99, bus["trust_score"] + 10)
    bus["status"] = "VERIFIED_LIVE" if bus["verified_pings"] >= 2 else "UNVERIFIED_PING"
    return True, f"Accepted ping -> {bus['status']} (Trust: {bus['trust_score']}%)"


st.title("Smart Transit Tracker & Disruption Predictor")
st.caption("Kolkata Private Bus Corridors (201, 32A) — Live Query, Anti-Spoof Pings & Zero-Rider Fallback")

tab1, tab2, tab3 = st.tabs(["Route & ETA Search", "Submit Rider Ping", "Fleet & Fallback Controls"])

with tab1:
    all_stops = sorted({name for r in st.session_state.routes.values() for name, _ in r["stops"]})
    col1, col2 = st.columns(2)
    origin = col1.selectbox("Origin", all_stops, index=all_stops.index("Dunlop") if "Dunlop" in all_stops else 0)
    dest = col2.selectbox("Destination", all_stops, index=all_stops.index("Sector V") if "Sector V" in all_stops else 0)

    best_eta = None
    best_msg = ""

    for code, rdata in st.session_state.routes.items():
        stop_names = [s[0] for s in rdata["stops"]]
        if origin in stop_names and dest in stop_names:
            o_idx = stop_names.index(origin)
            d_idx = stop_names.index(dest)
            if o_idx < d_idx:
                seg_km = rdata["stops"][d_idx][1] - rdata["stops"][o_idx][1]
                st.subheader(f"Route {code} ({rdata['label']}) — {seg_km:.1f} km")
                route_pings = sum(b["verified_pings"] for b in st.session_state.buses if b["route_code"] == code)
                if route_pings == 0:
                    st.warning(f"0 verified rider pings on Route {code}: using historical baseline speeds.")

                for b in st.session_state.buses:
                    if b["route_code"] == code:
                        eta = compute_eta_min(rdata["stops"], b, d_idx)
                        if eta is not None:
                            near_stop = rdata["stops"][b["stop_idx"]][0]
                            spd = effective_speed(b)
                            st.write(
                                f"- **Bus #{b['bus_id']}** | Near: **{near_stop}** | "
                                f"Speed: `{spd:.1f} km/h` | ETA: **`{eta:.1f} min`** | "
                                f"Trust: `{b['trust_score']}%` (`{b['status']}`)"
                            )
                            if best_eta is None or eta < best_eta:
                                best_eta = eta
                                best_msg = f"Board Bus #{b['bus_id']} on Route {code} (~{eta:.1f} min to {dest})"

    if best_eta is not None:
        st.success(f"Recommendation: {best_msg}")
    else:
        st.info("No forward corridor match found for this origin-destination pair.")

with tab2:
    bus_ids = [b["bus_id"] for b in st.session_state.buses]
    chosen_id = st.selectbox("Select Bus ID", bus_ids)
    bus = next(b for b in st.session_state.buses if b["bus_id"] == chosen_id)
    r_stops = st.session_state.routes[bus["route_code"]]["stops"]

    stop_choice = st.selectbox(
        "Reported Stop",
        range(len(r_stops)),
        format_func=lambda i: f"[{i}] {r_stops[i][0]} ({r_stops[i][1]:.1f} km)",
    )
    spd_input = st.number_input("Reported Speed (km/h)", min_value=0.0, max_value=100.0, value=18.0, step=1.0)
    off_corr = st.checkbox("Simulate Off-Corridor / Fake Ping")

    if st.button("Send Ping"):
        ok, msg = apply_ping(bus, len(r_stops), stop_choice, spd_input, off_corr)
        if ok:
            st.success(msg)
        else:
            st.error(msg)

with tab3:
    c1, c2 = st.columns(2)
    if c1.button("Simulate 0 Active Riders (Fallback)"):
        for b in st.session_state.buses:
            b["verified_pings"] = 0
            b["current_speed"] = b["baseline_speed"]
            b["trust_score"] = 52
            b["status"] = "HISTORICAL_FALLBACK"
        st.info("Zero-rider fallback active across all buses.")

    if c2.button("Reset Demo Data"):
        st.session_state.routes, st.session_state.buses = seed_data()
        st.success("Reset to default routes and buses.")

    st.dataframe(st.session_state.buses, use_container_width=True)
