---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 85
---

# Steps in Collection of Sputum

**1. Prerequisites and Container Selection**
*   The specimen must be collected in a sterile, **wide-mouthed**, leak-proof, and tightly screw-capped container. 
*   A wide mouth ensures that the patient can expectorate easily without contaminating the exterior of the container.

**2. Patient Preparation and Instructions**
*   The patient should be instructed to rinse their mouth with water prior to sample collection to minimize contamination with normal oral flora.
*   The patient must take a deep breath and produce a **deep cough from the chest** to bring up authentic lower respiratory secretions. 
*   The patient should be explicitly told to avoid spitting mere saliva or postnasal discharge into the container.

**3. Timing and Number of Samples**
*   **Early morning sample:** This is the most ideal specimen as it contains pooled overnight secretions, yielding the highest concentration of pathogens.
*   **Spot sample:** Collected immediately under supervision when the patient presents to the clinic or laboratory.
*   *Specific Protocol for [[Mycobacterium tuberculosis]]:* For the diagnosis of pulmonary tuberculosis, multiple samples are recommended. Standard protocols typically require two samples: one spot sample and one early morning sample on the following day. In some guidelines, morning specimens on three consecutive days are collected. If the sputum is scanty, a 24-hour pooled specimen may be collected.

**4. Alternative Collection Methods**
When a patient is unable to spontaneously expectorate sputum (unproductive cough), alternative invasive or semi-invasive methods are utilized to obtain lower respiratory samples:
*   **Induced sputum:** Sputum production is stimulated using aerosolized hypertonic saline.
*   **Bronchoalveolar lavage (BAL) or Bronchial washings:** Collected directly from the lungs via bronchoscopy.
*   **Endotracheal aspirate:** Primarily used for intubated patients on mechanical ventilation.
*   **Laryngeal swab:** Used to stimulate a cough reflex and catch secretions when standard sputum is unavailable.
*   **Gastric aspirate / Gastric washings:** Highly useful in children and infants, as they tend to swallow their sputum rather than expectorating it.

**5. Transport and Storage**
*   Specimens should be tightly sealed and delivered to the laboratory as soon as possible after collection to ensure the viability of fastidious organisms.
*   Immediate transport is especially critical for fragile pathogens like *[[Haemophilus influenzae]]* and *Streptococcus pneumoniae*.
*   Anaerobic culture is *not* routinely performed on expectorated sputum because the sample is inevitably contaminated with the anaerobic normal flora of the mouth during expectoration.

---

### **Quality Assessment of Sputum Specimen**

Before processing the sample for definitive culture, a Gram stain is evaluated under low power field (LPF) magnification (10x objective) to determine the microscopic quality of the specimen. This helps differentiate true lower respiratory secretions from upper respiratory (salivary) contamination.

| Quality of Specimen | Pus cells (Polymorphonuclear Leukocytes) | Epithelial cells (Squamous) | Interpretation |
| :--- | :--- | :--- | :--- |
| **Good Quality (Ideal)** | > 25 per LPF | < 5 per LPF | Indicates true lower respiratory origin; proceed with culture. |
| **Poor Quality (Reject)** | < 25 per LPF | > 10 per LPF | Indicates heavy saliva contamination; sample is rejected and a new specimen is requested. |

---

### **Helpful Mnemonic for Sputum Collection**
**SPUTUM**
**S** - **S**terile, wide-mouthed container.
**P** - **P**us cells must be > 25 per LPF for a good sample.
**U** - **U**ncontaminated by saliva (< 5 epithelial cells).
**T** - **T**ransport to the lab immediately.
**U** - **U**se an early morning sample for the best microbial yield.
**M** - **M**ultiple samples (spot + morning) needed for Tuberculosis.

> [!warning] Diagram Alert
> Flowchart demonstrating the steps of sputum collection, transport, and microscopic screening criteria for accepting or rejecting the sample for culture.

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
