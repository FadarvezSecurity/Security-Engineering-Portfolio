# DoS attack simulation

Emulated a denial-of-service attack in an isolated lab to validate the attack path from reconnaissance to measurable impact.

## Setup

Two virtual machines (attacker and target) on an isolated, host-only network. No traffic left the lab.

## Approach

1. **Reconnaissance:** mapped the network with Nmap to identify the target host and its exposed services.
2. **Attack:** flooded an exposed service on the target from the attacker VM.
3. **Verification:** measured target CPU usage and responsiveness against a baseline.

## Result

Target CPU spiked and responsiveness degraded during the flood, then recovered when it stopped, confirming the attack as the cause.
