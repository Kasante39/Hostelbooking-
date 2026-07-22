"""
End-to-end automated API test for Hostel Booking Module
"""
import urllib.request
import urllib.error
import json
import sys

# Force UTF-8 output on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE = "http://127.0.0.1:5000"
PASS = "[PASS]"
FAIL = "[FAIL]"

def get(path):
    req = urllib.request.urlopen(f"{BASE}{path}", timeout=5)
    return json.loads(req.read().decode())

def post(path, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(f"{BASE}{path}", data=data, headers={"Content-Type": "application/json"})
    res = urllib.request.urlopen(req, timeout=5)
    return json.loads(res.read().decode())

def patch(path, payload):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(f"{BASE}{path}", data=data, headers={"Content-Type": "application/json"}, method="PATCH")
    res = urllib.request.urlopen(req, timeout=5)
    return json.loads(res.read().decode())

def test(label, cond, detail=""):
    mark = PASS if cond else FAIL
    print(f"  {mark}  {label}" + (f"  →  {detail}" if detail else ""))
    return cond

all_pass = True

print("\n======= Hostel Booking Module - API Tests =======\n")

# 1. GET /api/hostels
print("1. GET /api/hostels")
r = get("/api/hostels")
all_pass &= test("success=True",       r["success"])
all_pass &= test("5 hostels seeded",   len(r["hostels"]) == 5, str([h["name"] for h in r["hostels"]]))

# 2. GET /api/room-types
print("\n2. GET /api/room-types")
r2 = get("/api/room-types")
all_pass &= test("success=True",       r2["success"])
all_pass &= test("4 room types",       len(r2["room_types"]) == 4, str([rt["label"] for rt in r2["room_types"]]))

hostel_id   = r["hostels"][0]["id"]      # St. Theresa's
room_type_id= r2["room_types"][0]["id"]  # 1-in-1 Room

# 3. GET /api/availability
print("\n3. GET /api/availability")
r3 = get(f"/api/availability?hostel_id={hostel_id}")
all_pass &= test("success=True",       r3["success"])
all_pass &= test("4 room types in availability", len(r3["availability"]) == 4)

# 4. POST /api/bookings
print("\n4. POST /api/bookings")
payload = {
    "hostel_id":    hostel_id,
    "room_type_id": room_type_id,
    "student_name": "Ngozi Adeyemi",
    "student_email":"ngozi@univ.edu.ng",
    "student_phone":"08034567890",
    "matric_number":"CSC/2021/047",
    "move_in_date": "2026-09-01",
    "notes": "I prefer a quiet environment."
}
r4 = post("/api/bookings", payload)
all_pass &= test("success=True",        r4["success"])
ref_code = r4["booking"]["reference_code"]
booking_id = r4["booking"]["id"]
all_pass &= test("reference code generated", ref_code.startswith("HST-"), ref_code)
all_pass &= test("hostel_name present",  r4["booking"]["hostel_name"] == "St. Theresa's", r4["booking"]["hostel_name"])
all_pass &= test("status=confirmed",     r4["booking"]["status"] == "confirmed")

# 5. GET /api/bookings/lookup?ref=
print("\n5. GET /api/bookings/lookup?ref=")
r5 = get(f"/api/bookings/lookup?ref={ref_code}")
all_pass &= test("found by ref code",    r5["success"] and len(r5["bookings"]) == 1)
all_pass &= test("correct student name", r5["bookings"][0]["student_name"] == "Ngozi Adeyemi")

# 6. GET /api/bookings/lookup?email=
print("\n6. GET /api/bookings/lookup?email=")
r6 = get("/api/bookings/lookup?email=ngozi@univ.edu.ng")
all_pass &= test("found by email",       r6["success"] and len(r6["bookings"]) >= 1)

# 7. GET /api/bookings (admin)
print("\n7. GET /api/bookings (admin)")
r7 = get("/api/bookings")
all_pass &= test("success=True",         r7["success"])
all_pass &= test("at least 1 booking",   len(r7["bookings"]) >= 1)

# 8. PATCH /api/bookings/<id> → completed
print("\n8. PATCH /api/bookings — update status to completed")
r8 = patch(f"/api/bookings/{booking_id}", {"status": "completed"})
all_pass &= test("success=True",         r8["success"])
all_pass &= test("status=completed",     r8["booking"]["status"] == "completed")

# 9. GET /api/stats
print("\n9. GET /api/stats")
r9 = get("/api/stats")
all_pass &= test("success=True",         r9["success"])
all_pass &= test("total_bookings >= 1",  r9["stats"]["total_bookings"] >= 1)
all_pass &= test("total_revenue > 0",    r9["stats"]["total_revenue"] > 0, f"NGN {r9['stats']['total_revenue']:,.0f}")

print("\n" + "="*48)
print("  ALL TESTS PASSED" if all_pass else "  SOME TESTS FAILED")
print("="*48 + "\n")
