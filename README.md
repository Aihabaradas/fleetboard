How I used AI to complete this task
I used AI mainly to help set up the basic structure for the Leaflet.js map and the CSS layout. Since I wasn’t allowed to use extra Python libraries, I used AI to figure out a better approach—handling the map display on the browser side (JavaScript) while keeping the Python backend simple using only built-in tools.

What colour/status logic I chose and why
I went with a simple traffic-light color system because it’s easy to understand at a glance:

Green (Active): Everything is working normally
Yellow (Idle): The device is on but not moving, so it might need attention
Red (Low Battery): Urgent issue that needs to be fixed soon
Grey (Offline): No signal or data, so the status is unknown

One thing I would add if this were a real product
If this were a real system, I’d add geofencing alerts. That way, if a vehicle goes outside a safe area or enters a restricted zone, the system could highlight it on the map and send a notification. It would make the dashboard more useful, not just for monitoring but also for security.
