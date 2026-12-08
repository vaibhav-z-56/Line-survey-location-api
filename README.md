# Line Survey Location POC API

A small local FastAPI backend for demonstrating a general location list and
user-specific location lists. The user ID is supplied as request metadata in
the `X-Demo-User-Id` HTTP header.

> This is only a POC. The demo user ID is not authentication. Anyone who can
> call the API can supply another ID. Do not use this approach for production.

## 1. Requirements

- Python 3.10 or later
- Internet access once, to install the Python packages

## 2. Start the backend on Windows

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

If PowerShell blocks activation, use this command for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

The API will be available at:

- `http://127.0.0.1:8000`
- Interactive API docs: `http://127.0.0.1:8000/docs`

## 3. Try the endpoints

### General location list

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/locations
```

Returns all sample locations.

### User 1001

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/locations -Headers @{"X-Demo-User-Id"="1001"}
```

Returns only Cargill locations.

### User 1002

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/locations -Headers @{"X-Demo-User-Id"="1002"}
```

Returns only Nucor Steel locations.

### User 1003

```powershell
Invoke-RestMethod http://127.0.0.1:8000/api/locations -Headers @{"X-Demo-User-Id"="1003"}
```

Returns only Refresco locations.

An unknown ID returns HTTP 404.

## 4. Response shape

The `locations` property is a flat array, matching the fields used by the
uploaded `location-tree.js` and `location-picker.jsx`:

```json
{
  "mode": "user-scoped-demo",
  "demoUserId": "1001",
  "locations": [
    {
      "locationId": "ENT-100",
      "facilityName": "Cargill",
      "level": "enterprise",
      "parentPath": ""
    },
    {
      "locationId": "SITE-110",
      "facilityName": "Blair Corn Milling",
      "level": "site",
      "parentPath": "Cargill"
    }
  ]
}
```

The full response contains all descendants for the assigned locations. Keep
the parent records in the response so the tree can be assembled correctly.

## 5. Change user-to-location assignments

Edit `USER_LOCATIONS` in `data.py`. For each demo user, include the location
and all of its parent locations. The `locations_for(...)` helper selects
records from the general list by ID.

## 6. Connect the React demo

The current uploaded `LocationPicker` imports `AMP_LOCATIONS` directly from
`mock-amp.js`. For this POC, make it receive locations as a prop instead.

In `location-picker.jsx`:
- Remove `AMP_LOCATIONS` from the import from `mock-amp.js`.
- Change the component signature to `LocationPicker({ value, onChange, locations })`.
- Change the initial collapsed state to use `locations.filter(...)`.
- Change `locationTree(AMP_LOCATIONS, search)` to `locationTree(locations, search)`.
- In the `toggle` function, replace both references to `AMP_LOCATIONS` with `locations`.

In `home.jsx`, inside `ImportSurveyDialog`:
1. Add state: `const [locations, setLocations] = useState([]);`
2. Add state for an error message if you want to display API errors.
3. After the demo sign-in step, request the API using the entered demo ID:

```js
const response = await fetch('http://127.0.0.1:8000/api/locations', {
  headers: { 'X-Demo-User-Id': demoUserId }
});
if (!response.ok) throw new Error('Could not load locations');
const data = await response.json();
setLocations(data.locations);
setStep('location');
```

4. Render the picker as:

```jsx
<LocationPicker
  value={location}
  onChange={l => setPath([l])}
  locations={locations}
/>
```

Use the correct host address for the device:
- Web browser on the same PC: `http://127.0.0.1:8000`
- Android emulator: `http://10.0.2.2:8000`
- Physical Android/iPhone: use the PC's LAN IP, for example `http://192.168.1.20:8000`, and ensure both devices are on the same network and the firewall allows port 8000.

The backend is started with `--host 0.0.0.0` so other devices on the LAN can reach it.

## Important POC boundary

This demonstrates location filtering based on a manually supplied user ID. It does
not demonstrate Okta login, access-token validation, or secure AMP authorization.
Those require a real identity/token flow and server-side permission checks.
