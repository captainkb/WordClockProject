# English Word Clock — Development milestones

The objective is to learn through the complete development journey, rather than simply finish a clock. After an initial AI-assisted design, AI usage was restricted to documentation. Software, hardware, mechanical design and integration are hands-on; mistakes and iterations are part of learning.

![Photographic milestone timeline](images/word-clock-milestones-illustrated.png)

## Milestone log

| Date (2026) | Milestone |
|---|---|
| 23 OCT | **Inspiration** — Saw a word clock in a shop window. |
| LATE OCT / EARLY NOV | **Material sourcing** — Gathered and ordered components. |
| 06 NOV | **First LED base & prototype** — Printed the first base and built a prototype for software development. |
| 08 NOV | **LED control software** — Implemented simple LED control and tested it. |
| AFTER 08 NOV | **Proof of concept** — Validated LED operation and began housing sketches. |
| NOV · DATE UNKNOWN | **Learning-first decision** — After an AI-assisted first design, restricted AI to documentation. Own the software, hardware and integration; learn from mistakes. |
| 22 NOV (screen date) | **Housing CAD** — Fusion 360 section analysis of the housing assembly. *Date visible on screen; year inferred. |
| 26 NOV | **First housing assembly** — Assembled the housing without integrated LEDs. |
| 01 DEC | **Integration review** — Checked electronics fit in the first housing and identified changes for the second prototype. |
| 11 DEC | **Second prototype** — Printed the revised prototype using integration lessons. |
| 12 DEC | **Integration & open challenges** — Powered LED and faceplate tests recorded on video. Voltage drop / colour shift and possible word-display algorithm issues were identified. |
| 24 DEC | **Voltage-drop fault isolation & repair** — Powered the clock, measured the voltage at successive LED connections (down to 2.4 V), localized a defective inter-LED solder joint and repaired it. Voltage at the repaired connection restored to 5.0 V (+2.6 V); full-load validation pending. |

## Photographic evidence

Milestone dates are from the project log. JPEG capture times are unavailable in the uploaded copies. Images are grouped by visible content and, where useful, sequential filenames; assignments are not exact capture-date claims. The CAD screen shows Sunday 22 November (2026 inferred from context). Both video recording dates are verified from the original Apple QuickTime creation-date field. The general container creation-time field instead shows 13 December and is not used as the recording date.

The earlier JPEGs and video stills are metadata-free publication copies. Original videos are not included. The two 24 December PNG photographs were supplied by the project owner; the date follows the repair report.


### 6–8 Nov: early LED prototype (related evidence)


![Green LED carrier with mounted strips and temporary wiring](images/word-clock/early-led-carrier.jpg)

*Green LED carrier with mounted strips and temporary wiring. Visual match only; exact date unknown. Source: `3FDCD881-885D-4CAD-90FC-77306CA12B55.jpeg`.*

![Green carrier with partly mounted LED strips](images/word-clock/first-led-carrier.jpg)

*Green carrier with partly mounted LED strips. Visual match and filename sequence; exact date unknown. Source: `IMG_2059.jpeg`.*


### 22 Nov: CAD design


![Fusion 360 housing section analysis; screen shows Sun 22 Nov](images/word-clock/housing-cad.jpg)

*Fusion 360 housing section analysis; screen shows Sun 22 Nov. Visible screen date; year inferred from context. Source: `5DFDE9A9-D819-476F-9DB6-746C06F5DDAA.jpeg`.*


### 26 Nov: first housing assembly


![Green carrier seated inside black housing, without LED strips on visible face](images/word-clock/first-housing-fit-a.jpg)

*Green carrier seated inside black housing, without LED strips on visible face. Visual match and filename sequence; exact date unknown. Source: `IMG_2067.jpeg`.*

![Alternate view of first housing and green carrier](images/word-clock/first-housing-fit-b.jpg)

*Alternate view of first housing and green carrier. Visual match and filename sequence; exact date unknown. Source: `IMG_2068.jpeg`.*


### 1 Dec: electronics integration review


![Black housing with controller, RTC module and temporary wiring](images/word-clock/first-housing-wiring.jpg)

*Black housing with controller, RTC module and temporary wiring. Visual match and filename sequence; exact date unknown; possibly earlier. Source: `IMG_2065.jpeg`.*

![First housing electronics and mounting points](images/word-clock/electronics-fit-a.jpg)

*First housing electronics and mounting points. Visual match and filename sequence; exact date unknown. Source: `IMG_2089.jpeg`.*

![Alternate view of first housing electronics](images/word-clock/electronics-fit-b.jpg)

*Alternate view of first housing electronics. Visual match and filename sequence; exact date unknown. Source: `IMG_2090.jpeg`.*

![Controller and RTC wiring detail](images/word-clock/controller-detail.jpg)

*Controller and RTC wiring detail. Visual match and filename sequence; exact date unknown. Source: `IMG_2091.jpeg`.*

![RTC module and wiring detail](images/word-clock/rtc-detail.jpg)

*RTC module and wiring detail. Visual match and filename sequence; exact date unknown. Source: `IMG_2092.jpeg`.*


### 11 Dec: second prototype


![Green LED carrier beside revised red carrier](images/word-clock/carrier-comparison-a.jpg)

*Green LED carrier beside revised red carrier. Visual match and filename sequence; exact date unknown. Source: `IMG_2162.jpeg`.*

![Alternate comparison of green and red carriers](images/word-clock/carrier-comparison-b.jpg)

*Alternate comparison of green and red carriers. Visual match and filename sequence; exact date unknown. Source: `IMG_2163.jpeg`.*


### 12 Dec: second-prototype integration/testing


![Red housing with controller and temporary wiring](images/word-clock/second-housing-wiring-a.jpg)

*Red housing with controller and temporary wiring. Visual match and adjacent video numbering; exact date unknown. Source: `IMG_2184.jpeg`.*

![Alternate view of revised housing electronics](images/word-clock/second-housing-wiring-b.jpg)

*Alternate view of revised housing electronics. Visual match and adjacent video numbering; exact date unknown. Source: `IMG_2185.jpeg`.*

![Red letter faceplate during testing](images/word-clock/second-faceplate.jpg)

*Red letter faceplate during testing. Visual match and adjacent video numbering; exact date unknown. Source: `IMG_2188.jpeg`.*

![Powered red faceplate with illuminated characters](images/word-clock/illuminated-faceplate.jpg)

*Powered red faceplate with illuminated characters. Visual match and adjacent video numbering; exact date unknown. Source: `IMG_2190.jpeg`.*

![LED matrix during powered test (video still)](images/word-clock/led-test-video-frame.jpg)

*LED matrix during powered test (video still). Apple QuickTime capture metadata: 2026-12-12 13:23:27 +01:00. Source: `IMG_2186.mov`.*

![Red faceplate during test (video still)](images/word-clock/faceplate-test-video-frame.jpg)

*Red faceplate during test (video still). Apple QuickTime capture metadata: 2026-12-12 13:23:45 +01:00. Source: `IMG_2187.mov`.*


### 24 Dec: voltage-drop investigation and repair

**Problem.** During integration, voltage drop was identified along the WS2812B LED assembly. The measured voltage fell to **2.4 V** at the faulty section before repair (project owner report). The nominal LED supply is 5 V; the actual upstream voltage was not recorded, so the exact voltage difference across the joint is not established.

**Diagnostic method (performed by the project owner).**

1. Connect the clock to its power source.
2. With the LED assembly powered, systematically measure the voltage at every successive LED connection.
3. Identify the connection where the voltage drops, isolating the fault to the interconnection between two LEDs.
4. Repair the defective solder joint.

**Root cause:** A defective inter-LED solder joint, consistent with excess connection resistance. The individual affected supply pad (+5 V or GND) was not specified.

**Result:** The project owner measured **5.0 V** at the same connection after repair, compared with **2.4 V** before repair. This is a recovery of **2.6 V**, restoring the measured voltage to the nominal 5 V supply. The immediate repair check passed; the wider load test remains pending. The repaired assembly is pictured powered. The photographs record the location and repair, not quantitative voltage measurements.

![Before repair: marked defective solder connection](images/word-clock/voltage-drop-fault-location.png)

*Before repair — the white circle marks the identified inter-LED solder connection.*

![After repair: powered assembly with marked repaired connection](images/word-clock/voltage-drop-repaired-joint.png)

*After repair — the white circle marks the reworked area on the powered LED carrier.*

**Pending validation and lessons learned.**

- Repeat voltage measurements at the power input, immediately before and after the repaired connection, and at the final LED.
- Check voltage stability and colour consistency at the maximum intended brightness within the power supply and wiring current ratings.
- Record the measured supply voltage, LED pattern, brightness and voltage readings during the full intended-load test. The repair check already demonstrated recovery from 2.4 V to 5.0 V at the same connection.
- Inspect and electrically check solder interconnections before final diffuser installation.

## Open issues

- LED voltage-drop fault: resolved at the repaired connection (2.4 V before, 5.0 V after). Broader validation under maximum intended load and confirmation of colour consistency remain pending.
- Potential word-display algorithm issues: still under investigation.

