---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 487
---

# Instruments Used in Urology

Urological instruments are largely categorized into catheters, endoscopic equipment (scopes), and specific surgical tools for procedures like Transurethral Resection of the Prostate (TURP) and stone management.

## 1. Catheters and Drainage Tubes

### Foley's Catheter
This is a self-retaining catheter used for urinary drainage. The size is denoted in French (Fr) units (outer circumference).

**Types based on Material:**
*   **Latex/Rubber:** Used for short duration (up to 25–30 days).
*   **Silicone:** Inert material, causes less tissue reaction. Used for long duration (up to 90 days/3 months). Useful in patients with latex allergy.

**Types based on Channels:**
1.  **Two-way Foley's:** Standard catheter. One channel for urine drainage, one for inflating the balloon.
2.  **3-way Foley's catheter:** Has an additional third channel for irrigation.
    *   **Indication:** Used in cases of [[hematuria]] or post-TURP to flush out clots (continuous bladder irrigation).

**Color Coding of Foley's Catheters (French Size):**

| Color | Size (Fr) |
| :--- | :--- |
| White | 12 Fr |
| Green | 14 Fr |
| Orange | 16 Fr |
| Red | 18 Fr |
| Yellow | 20 Fr |
| Purple | 22 Fr |
| Blue | 24 Fr |

> **Mnemonic for Colors:** **W**hite (12), **G**reen (14), **O**range (16), **R**ed (18) -> **W**ho **G**oes **O**n **R**unning?

**> [!warning] Diagram Alert
> Drawing of a 2-way vs 3-way Foley's catheter cross-section showing the internal lumens**

### Other Catheters
*   **Malecot’s catheter:** A self-retaining rubber catheter with a flower-like tip (wings) that expands. Used for nephrostomy or gastrostomy.
*   **Suprapubic catheter (SPC):** Used for drainage via the suprapubic route when urethral catheterization fails (e.g., urethral stricture, trauma).

---

## 2. Urological Endoscopes

The **Urology stack** includes a monitor, camera unit, light source, and insufflator.

### Cystoscope
Used to visualize the [[urethra]] and [[urinary bladder]].
*   **Rigid Cystoscope:** Better optics and larger working channel. Requires general or spinal anesthesia.
*   **Flexible Cystoscope:** Used under local anesthesia. More comfortable for the patient.
*   **Viewing Angles:**
    *   **0°:** For urethra (direct vision).
    *   **30°:** For bladder base and posterior wall.
    *   **70°:** For bladder dome and anterolateral walls.
*   **Uses:** Diagnosis of bladder tumor, urethral stricture, [[cystitis]]; therapeutic procedures like biopsy or stent removal.

### Ureteroscope (URS)
*   **Semirigid Ureteroscope:** Used for the lower [[ureter]] (up to the pelvic brim).
*   **Flexible Ureteroscope (RIRS):** Can navigate up to the renal pelvis and calyces. Used for **Retrograde Intrarenal Surgery (RIRS)**.

### Nephroscope
*   Used for **Percutaneous Nephrolithotomy (PCNL)**.
*   Introduced percutaneously into the kidney to visualize and remove large renal stones (e.g., Staghorn calculus).

---

## 3. Instruments for TURP (Transurethral Resection of the Prostate)

**> [!warning] Diagram Alert
> Schematic of a Resectoscope showing the sheath, working element, and loop**

### Resectoscope
The primary instrument used for resecting prostate tissue or bladder tumors.
*   **Sheath:** Outer tube that maintains the channel.
*   **Obturator:** Used to insert the sheath blindly (to avoid injury) before placing the telescope.
*   **Working Element:** Mechanism that moves the cutting loop back and forth.
*   **Telescope/Light Source:** For visualization.

### Loops and Electrodes
*   **Cutting Loop:** Used to chip away prostatic tissue. Can be Monopolar (requires glycine irrigation) or Bipolar (can use saline irrigation).
*   **Collins knife:** An electrode used for incision of the bladder neck or strictures.
*   **Roller ball:** Used for coagulation/hemostasis.

### Ellik Evacuator
*   A glass or plastic bulb with a rubber suction pump.
*   **Use:** Attached to the resectoscope sheath to suction out bladder chips (resected tissue) and blood clots during and after TURP.

---

## 4. Stone Management Instruments

### Dormia Basket
*   A wire basket (helical or flat wire) used to retrieve stones.
*   **Indication:** Extraction of ureteric stones (usually <5mm) or stone fragments after lithotripsy.

### Lithotrite
*   **Mechanical Lithotrite:** Heavy metal instrument with jaws used to crush large bladder stones (Litholapaxy).
*   **Cystolithotrity:** Can be done optically (visualizing the stone while crushing).

---

## 5. Stents and Dilators

### Double J Stent (DJ Stent)
*   A hollow tube with coils (pigtails) at both ends.
*   **Function:** One coil sits in the renal pelvis, the other in the bladder. This prevents migration.
*   **Uses:**
    *   Relieve [[ureteric obstruction]] (e.g., stone, stricture).
    *   Post-procedure (after ureteroscopy/pyeloplasty) to allow healing and prevent stricture.
    *   **Maiden Waist Deformity:** Seen in Retroperitoneal fibrosis; DJ stent helps maintain patency.

### Urethral Bougies (Dilators)
*   **Lister's Bougies:** Metal rods with a curved tip used to dilate urethral strictures.
*   **Filiforms and Followers:** Used for tight strictures.

### Otis Urethrotome
*   Used for internal urethrotomy (cutting a stricture internally) to widen the caliber of the urethra before inserting a resectoscope.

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
