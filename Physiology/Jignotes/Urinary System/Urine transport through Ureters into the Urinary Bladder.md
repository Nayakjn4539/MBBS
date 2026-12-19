---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 304
---

# Urine transport through Ureters into the Urinary Bladder

### Overview of Urine Transport

The transport of urine from the kidneys to the [[urinary bladder]] is an active, regulated process. Once fluid leaves the collecting ducts of the kidney, its composition remains essentially unchanged as it flows through the renal calyces, renal pelvis, and the [[ureters]] to be stored in the urinary bladder. The primary driving forces for this transport are **gravity** and rhythmic peristaltic contractions of the ureteral wall. 

In adults, the ureters are muscular tubes measuring approximately **25 to 35 centimeters (10–14 inches)** in length.

### Mechanism of Ureteral Peristalsis

The movement of urine is not merely a passive drop; it relies on an intrinsic propulsive mechanism.

*   **Pacemaker Activity:** Urine flowing from the collecting ducts stretches the renal calyces. This stretch increases the inherent pacemaker activity of specialized tissue located close to the calyces.
*   **Peristaltic Waves:** The pacemaker cells initiate peristaltic contractions at a frequency of approximately **one wave per minute**. 
*   **Propagation:** These peristaltic waves spread from the renal pelvis downward along the entire length of the [[ureter]], generating pressure that forces urine aborally (toward the bladder).

### Innervation and Autonomic Regulation

The walls of the ureters are composed of visceral smooth muscle and contain a rich network of nerves, including an intramural plexus of neurons that extends along their entire length.

| Autonomic System | Effect on Ureteral Smooth Muscle | Result on Urine Transport |
| :--- | :--- | :--- |
| **Parasympathetic Nervous System** | Excitatory | **Enhances** peristaltic contractions and increases forward propulsion. |
| **Sympathetic Nervous System** | Inhibitory | **Inhibits** peristaltic contractions and decreases motility. |

*Mnemonic:* **P**arasympathetic **P**ushes peristalsis; **S**ympathetic **S**tops it.

### The Ureterovesical Junction & Reflux Prevention

The anatomical insertion of the ureters into the bladder is highly specialized to allow forward flow while strictly preventing the retrograde flow of urine.

*   **Oblique Insertion:** The ureters enter the urinary bladder at the trigone region, coursing *obliquely* for several centimeters through the detrusor muscle of the bladder wall.
*   **Valvular Flap Mechanism:** A valvular flap is present at the entry point of the ureter at the base of the bladder. 
*   **Dynamic Compression:** The normal resting tone of the detrusor muscle compresses the intramural portion of the ureter. 
*   **Reflux Prevention:** During [[micturition]] or instances of bladder compression, the intravesical pressure rises. This pressure firmly closes the oblique ureteral passage, effectively preventing vesicoureteral reflux (the backflow of urine from the bladder to the kidneys).
*   **Forward Flow:** As a peristaltic wave travels down the ureter, it increases the intraluminal pressure of the ureter, overcoming the bladder wall compression. This temporarily forces the passage open, allowing a spurt of urine to enter the bladder.

> [!warning] Diagram Alert
> Cross-section of the urinary bladder and ureterovesical junction showing the oblique path of the ureter through the detrusor muscle, and the trigone region.

### Clinical Correlates

*   **Ureteric Pain:** The ureters are highly sensitive to stretch and distension. When they become obstructed and distended by kidney stones (renal calculi), intense ureteric pain (renal colic) occurs.
*   **Ureteral Spasm:** Obstruction can cause powerful, painful reflex spasms of the ureteral smooth muscle as the body attempts to force the stone downward.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
