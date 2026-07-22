import urllib.request
import json

base_url = "http://127.0.0.1:5000"

print("--- 1. Testing GET /api/services ---")
req = urllib.request.urlopen(f"{base_url}/api/services")
res = json.loads(req.read().decode())
print("Services status success:", res['success'])

print("\n--- 2. Testing GET /api/availability ---")
req = urllib.request.urlopen(f"{base_url}/api/availability?service_id=1&date=2026-08-01")
res = json.loads(req.read().decode())
print("Available slots count:", len(res['slots']))

print("\n--- 3. Testing POST /api/bookings ---")
booking_payload = json.dumps({
    "service_id": 1,
    "customer_name": "Jane Doe",
    "customer_email": "jane@example.com",
    "customer_phone": "+1-555-0199",
    "booking_date": "2026-08-01",
    "time_slot": "10:00",
    "notes": "Testing integration"
}).encode('utf-8')

post_req = urllib.request.Request(f"{base_url}/api/bookings", data=booking_payload, headers={'Content-Type': 'application/json'})
res = json.loads(urllib.request.urlopen(post_req).read().decode())
print("Created Booking Ref:", res['booking']['reference_code'])
ref_code = res['booking']['reference_code']

print("\n--- 4. Testing GET /api/bookings/<ref> ---")
req = urllib.request.urlopen(f"{base_url}/api/bookings/{ref_code}")
res = json.loads(req.read().decode())
print("Fetched Booking Customer:", res['booking']['customer_name'], "Status:", res['booking']['status'])

print("\n--- 5. Testing GET /api/stats ---")
req = urllib.request.urlopen(f"{base_url}/api/stats")
res = json.loads(req.read().decode())
print("Stats:", res['stats'])
