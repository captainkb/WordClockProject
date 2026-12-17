# English Word Clock — Bill of Materials

> Prototype V2 · BOM revision 0.1 · 17 December 2026 · Work in progress

This BOM documents the current hand-built prototype, not a finalized production design. The goal is to make the project reproducible while preserving the mistakes, discoveries and design iterations that are part of the learning process. AI assisted with documentation; the project owner performs the engineering and implementation.

## Bill of materials

Quantities refer to one clock. **Confirmed** means the component or its function has been confirmed by the project owner; it does not mean every purchasing specification has been finalized. **TBD** means to be determined. The LED count is a design target, not a verified as-built count.

### Electronics

| ID | Component | Qty | Specification | Status | Notes |
|---|---|---:|---|---|---|
| EL-01 | ESP32 development board | 1 pc | ESP32; exact board variant TBD | Confirmed | Microcontroller; GPIO18 drives LED data. |
| EL-02 | DS3231 RTC module | 1 pc | 3.3 V supply; I2C | Confirmed | SCL GPIO22; SDA GPIO21; SQW usage TBD. |
| EL-03 | Custom passive distribution board | 1 assembly | Hand-soldered pin headers / interconnections | Confirmed | Separate +5 V and GND rails; LED data interconnection. No level shifter or regulator. Includes header material. |
| EL-04 | Series resistor | 1 pc | 220 Ω; power rating and tolerance TBD | Confirmed | In series from GPIO18 to first WS2812B DIN; not a pull-down or level shifter. |
| EL-05 | WS2812B RGB LED strip | 114 LEDs (design target) | 5 V; strip density and exact installed count TBD | Target quantity | Cut into rows and connect data in sequence; verify length and mapping against CAD and firmware. |

### Power

| ID | Component | Qty | Specification | Status | Notes |
|---|---|---:|---|---|---|
| PW-01 | External DC power supply | 1 pc | 5 V DC; 2 A previously specified for prototype; actual label TBD | Rating to verify | Prototype supply, not a validated full-brightness rating; size for actual LED load and brightness limits. |
| PW-02 | DC power input connector / lead | 1 set | Connector type and polarity TBD | Confirmed | Brings external 5 V and GND to distribution board. |

### Wiring

| ID | Component | Qty | Specification | Status | Notes |
|---|---|---:|---|---|---|
| WR-01 | Hook-up wire | as needed set | Power and signal wire; gauge and lengths TBD | Confirmed | Power rails, I2C, data and inter-row connections. |
| WR-02 | Dupont / jumper connectors | as needed set | Header pitch and exact quantities TBD | Confirmed | Detachable board connections. |
| WR-03 | LED matrix connector lead | 1 set | 3 conductors: +5 V, GND, data; connector series TBD | Confirmed | Verify pinout and polarity before connecting. |

### Mechanical

| ID | Component | Qty | Specification | Status | Notes |
|---|---|---:|---|---|---|
| ME-01 | Front word panel | 1 pc | 3D-printed; V2 red; CAD dimensions per project files | Confirmed | Letter cutouts form the clock face. |
| ME-02 | LED carrier / base | 1 pc | 3D-printed; dimensions per project files | Confirmed | Supports LED rows and alignment. |
| ME-03 | Rear enclosure / back panel | 1 pc | 3D-printed; V2 red; dimensions per project files | Confirmed | Houses electronics and mounting points. |
| ME-04 | Screws / fasteners | as needed set | Thread, length and quantity TBD | Confirmed | Secure panels, carrier and electronics. |
| ME-05 | Brass threaded inserts | as needed set | Heat-set inserts; thread and quantity TBD | Confirmed | Enclosure mounting points. |
| ME-06 | Diffuser / optical spacing elements | optional set | Material and dimensions TBD | Optional | Not established as installed in V2; for optical refinement if needed. |

### Consumables

| ID | Component | Qty | Specification | Status | Notes |
|---|---|---:|---|---|---|
| CO-01 | Solder | as needed | Alloy and diameter TBD | Confirmed | LED strip joints and passive distribution board. |
| CO-02 | Electrical insulation tape | as needed | Electrical-grade tape | Confirmed | Temporary insulation and cable retention. |
| CO-03 | 3D-printing filament | as needed g | Polymer, mass and print settings TBD | Confirmed | Material for the three printed parts; do not count as additional assembled parts. |

## Electrical connections

| From | To | Signal / supply |
|---|---|---|
| External 5 V DC supply | Passive distribution board | +5 V and GND |
| Distribution board | ESP32 5V/VIN and GND | Power; confirm board-specific input pin |
| Distribution board | WS2812B +5 V and GND | LED power |
| ESP32 3V3 | DS3231 VCC | 3.3 V |
| ESP32 GND | DS3231 GND | Common ground |
| ESP32 GPIO22 | DS3231 SCL | I²C clock |
| ESP32 GPIO21 | DS3231 SDA | I²C data |
| ESP32 GPIO18 | 220 Ω series resistor → first WS2812B DIN | LED data (3.3 V logic) |
| Each LED row DOUT | Next row DIN | Serial data; exact physical row routing to be documented |

The custom distribution board is a passive, hand-soldered interconnection assembly. It distributes +5 V and GND and provides a connection for the 220 Ω data resistor. It does **not** implement logic-level shifting or voltage regulation. Keep the 5 V and 3.3 V supplies distinct and share ground. The RTC SQW and 32K pin usage have not been confirmed for the as-built prototype.

## Reproduction notes and open issues

- Use the CAD files for printed-part geometry and the firmware for LED mapping and configuration; exact file revisions are not recorded in this BOM.
- Confirm the installed LED count, strip density, connector pinouts, wire gauge, and fastener dimensions before purchasing or assembly.
- Verify the actual supply rating and worst-case LED current. The previously specified 5 V / 2 A supply is a prototype value, not a recommendation for driving every LED at maximum brightness.
- Voltage drop and LED colour changes were observed during prototype testing on 12 December 2026. Power injection topology and any corrective changes are still to be documented.
- The 220 Ω resistor is a series signal resistor, not a logic-level shifter. The 3.3 V ESP32 data output driving 5 V WS2812B LEDs is an as-built design choice whose logic margin has not been validated.
- Potential word-display algorithm issues remain under investigation. Reproducing V2 does not guarantee a fully validated clock.
- Costs, suppliers, order links and exact manufacturer part numbers are intentionally omitted until verified. The optional diffuser is not counted as an installed part.

## Revision history

| BOM revision | Date | Prototype | Change |
|---|---|---|---|
| 0.1 | 2026-12-17 | V2 | Initial owner-reviewed component list; corrected RTC voltage; documented passive distribution board and 220 Ω series resistor; unresolved specifications retained. |

Machine-readable copy: [word-clock-bom-v2.csv](word-clock-bom-v2.csv).
