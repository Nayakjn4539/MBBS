---
status: pending
tags: []
subject: Physiology
topic: Urinary System
up: 309
---

# Cystometrogram

### Definition
A cystometrogram is a graphical representation of the relationship between intravesical pressure and the volume of fluid within the [[urinary bladder]]. It is obtained through a diagnostic procedure known as cystometry, which evaluates the capacity, compliance, and reflex activity of the bladder.

### Procedure of Cystometry
* A urinary catheter is inserted into the urinary bladder to empty it completely.
* The bladder is then progressively filled with 50-mL increments of water or air.
* The intravesical pressure is continuously recorded as the volume increases, and the patient's subjective sensations are noted.

> [!warning] Diagram Alert
> Graph of a normal cystometrogram plotting intravesical pressure on the Y-axis against intravesical volume on the X-axis, clearly marking segments Ia, Ib, and II, along with points of first urge to void and marked fullness

### Phases of the Cystometrogram
The normal cystometrogram curve is divided into three distinct segments:

1. **Segment Ia (Initial Rise):** 
   * Represents an initial, slight rise in intravesical pressure.
   * Occurs when the first increments of fluid (usually up to 50 mL) are introduced into the completely empty bladder.

2. **Segment Ib (Plateau Phase / Tonus Limb):**
   * A long, nearly flat segment as further fluid increments are progressively added.
   * The bladder exhibits the property of **plasticity**, meaning that as the detrusor muscle is stretched, the initial tension produced is not maintained, allowing the bladder to accommodate accumulating urine without a significant rise in pressure.
   * The flatness of this curve is a direct physiological manifestation of the Law of Laplace.

3. **Segment II (Micturition Reflex Phase):**
   * A sudden, sharp, and steep rise in intravesical pressure.
   * Occurs when the bladder volume reaches a critical threshold, triggering the micturition reflex.

### The Law of Laplace
The physiological basis for the flat Segment Ib is explained by the Law of Laplace, which defines the pressure in a spherical viscus (like the bladder) with the following equation:

**Pressure = (2 × Wall Tension) / Radius**

* As the urinary bladder fills with urine, the wall tension of the detrusor muscle naturally increases.
* Concurrently, the bladder radius also increases.
* Because both the tension (numerator) and the radius (denominator) increase proportionately, the resulting intravesical pressure remains relatively constant and stable until the organ is nearly full. 

### Sensory Milestones During Filling
During a normal cystometric evaluation, the patient reports specific sensory milestones associated with bladder volumes:
* **First urge to void:** Typically felt at a bladder volume of approximately **150 mL**.
* **Marked sense of fullness (and discomfort):** Experienced when the bladder volume reaches approximately **400 mL**.

### Clinical Significance
* **Assessment of Bladder Dysfunctions:** The cystometrogram is a crucial urodynamic test for diagnosing conditions like neurogenic bladder, [[urinary incontinence]], and lower urinary tract obstructions.
* **Flaccid vs. Spastic Bladder:** It helps differentiate the effects of spinal cord transection and neurological lesions. For instance, in [[spinal shock]], the bladder is flaccid and overfills without triggering Segment II, while in a spastic neurogenic bladder, the reflex is hyperactive with a sharply rising pressure at much lower volumes.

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
