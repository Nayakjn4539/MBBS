---
status: pending
tags: []
subject: Surgery
topic: Urinary System
up: 425
---

### **Anatomy of the Male Urethra**

The male urethra is a fibromuscular tube that serves a dual purpose: it acts as a conduit for urine from the [[urinary bladder]] to the exterior and as a passage for semen from the ejaculatory ducts.

> [!warning] Diagram Alert
> Sagittal section of the male pelvis showing the course of the urethra through the prostate, urogenital diaphragm, and penis

#### **General Features**
*   **Extent:** It extends from the bladder neck to the external urethral meatus.
*   **Length:** Approximately **18–21 cm** long.
*   **Lining:** The urethral lining changes from transitional cell epithelium proximally to stratified squamous cell epithelium distally.

---

#### **Subdivisions of the Male Urethra**

The urethra is anatomically divided into four distinct parts. Clinically, it is often categorized into the **Proximal (Posterior)** urethra and the **Distal (Anterior)** urethra.

| Part | Location/Description | Key Features |
| :--- | :--- | :--- |
| **Prostatic Urethra** | Passes through the [[prostate gland]]. | • **Most distensible** part of the urethra.<br>• Extends from bladder neck to the verumontanum. |
| **Membranous Urethra** | Pierces the urogenital diaphragm (UD). | • **Shortest** and **least distensible** part.<br>• Surrounded by the voluntary external sphincter. |
| **Bulbar Urethra** | Located within the bulb of the penis. | • Site of the "bend" in the urethra.<br>• Surrounded by corpora spongiosa.<br>• Commonest site for urethral stricture (esp. post-gonococcal). |
| **Penile Urethra** | Runs through the pendulous part of the penis. | • **Longest** portion of the urethra.<br>• Surrounded by corpora spongiosa. |

> **Note:** The **Distal/Anterior Urethra** consists of the Penile and Bulbar urethra. The **Proximal/Posterior Urethra** consists of the Membranous and Prostatic urethra.

**Terminal Parts:**
*   **Fossa Navicularis:** The glandular part of the urethra located within the glans penis.
*   **External Urethral Meatus:** A vertical slit-like opening at the tip of the glans. It is the **narrowest portion** of the entire urethra.

---

#### **Sphincters and Continence Mechanisms**

Continence in males is maintained by two distinct sphincters:

**1. Internal Sphincter (Bladder Neck)**
*   **Type:** Smooth muscle.
*   **Function:** Acts as a **genital sphincter**. It closes during ejaculation to prevent retrograde ejaculation of semen into the bladder.

**2. External Sphincter**
*   **Location:** Surrounds the membranous urethra.
*   **Composition:** Consists of both smooth muscle and the striated rhabdosphincter.
*   **Innervation:** Supplied by the pudendal nerve (originating from spinal segments S2–4). It provides voluntary control.

---

#### **Clinical Examination and Palpation**

*   **Palpation of the Bulbar Urethra:** This can be felt clinically by lifting the scrotum and palpating in the midline of the perineum. This is useful to detect thickening, button-like depressions (strictures), periurethral abscess, or stones.
*   **Palpation of the Penile Urethra:** The body of the penis is palpated with the index finger and thumb to detect induration or stones.
*   **Digital Rectal Examination (DRE):** The prostatic urethra cannot be felt directly, but a large stone or a bougie passed into the urethra may be palpable through the rectum. In urethral stricture cases, the prostate is often flattened and barely perceptible due to high voiding pressures.

---

#### **Clinical Correlations**

**1. Catheterization Obstructions**
*   **Enlarged Prostate:** Obstruction is encountered after the catheter passes beyond the apex of the prostate (above the perineal membrane) due to kinking of the prostatic urethra.
*   **Urethral Stricture:** Obstruction is usually encountered below the perineal membrane, most commonly at the bulbar urethra.

**2. Urethral Strictures**
*   **Common Site:** The **Bulb** of the urethra is the commonest site for strictures, particularly post-gonococcal (70%).
*   **Investigation:** Retrograde Urethrogram (RGU) delineates the distal urethra, while Micturating Cystourethrography (MCU) delineates the proximal urethra.

**3. Congenital Anomalies**
*   **Hypospadias:** The urethral meatus opens proximally on the ventral aspect.
*   **Epispadias:** The urethral meatus opens proximally on the dorsal aspect.
*   **Posterior Urethral Valves:** Congenital folds in the posterior urethra (below the verumontanum) causing obstruction and a "cricket-ball bladder" in infants.

**4. Trauma**
*   **Bulbar Urethra:** Injury here (e.g., straddle injury) leads to superficial extravasation of urine into the superficial perineal pouch.
*   **Membranous Urethra:** Injury here is associated with pelvic fractures and results in deep extravasation.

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
