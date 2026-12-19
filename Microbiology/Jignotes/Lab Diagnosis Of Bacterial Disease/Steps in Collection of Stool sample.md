---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Bacterial Disease
up: 84
---

# Steps in Collection of Stool sample

### Types of Specimens for Gastrointestinal Bacterial Infections
*   **Fresh Stool specimen**: The most common and preferred sample for diagnosing gastrointestinal infections and [[food poisoning]].
*   **Mucus flakes and Pus**: The portions of the stool containing [[blood]], pus, or mucus must be selectively collected as they yield the highest concentration of pathogens (e.g., in [[Cholera]] or Bacillary dysentery).
*   **Rectal swab**: Collected when the patient is unable to produce stool, in infants, or for detecting a carrier state. Note: This is *not* satisfactory for all pathogens, such as [[Gram Negative Bacilli infections#Shigella species|Shigella species]].
*   **Ulcer swab**: The ideal specimen for Shigella species, taken directly from intestinal ulcers during a sigmoidoscopic examination.
*   **Vomitus or Suspected Food**: Collected primarily during suspected outbreaks of food poisoning.

### General Principles and Precautions for Collection
*   **Timing of Collection**: The specimen should be collected during the acute phase of the diarrheal disease and strictly *before* the initiation of any antimicrobial therapy. 
*   **Container Specifications**: Collect the sample in a clean, dry, sterile, wide-mouthed, leak-proof, and screw-capped specimen container.
*   **Avoid Contamination**: The sample must not be mixed with urine, toilet paper, or toilet water, as these can destroy fragile bacterial pathogens or introduce environmental contaminants.
*   **Interfering Substances**: Ensure collection occurs before the administration of interfering therapeutic substances such as kaolin, bismuth, barium sulfate, or antiamoebic drugs.

### Steps in Stool Collection
1.  Provide the patient with a clean, sterile wide-mouthed container.
2.  Instruct the patient to defecate into a clean, dry bedpan or over a plastic wrap draped over the toilet bowl. 
3.  Using a sterile applicator stick, transfer a representative portion of the feces (approximately 2–5 grams of solid stool or 2–5 mL of liquid stool) into the container.
4.  Specifically target any areas of the feces that appear abnormal (e.g., presence of mucus, blood, or pus cells).
5.  Tightly seal the cap to prevent leakage and drying.
6.  Properly label the container with the patient's details, date, and exact time of collection.

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step process of proper stool collection, from patient instruction to the selection of appropriate transport media

### Transport and Preservation
Bacterial pathogens of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] are often fragile and succumb rapidly to changes in pH, temperature, and drying.
*   **Immediate Processing**: Deliver to the microbiology laboratory and process immediately (within 1–2 hours of collection).
*   **Temperature**: Specimens suspected of containing Shigella species or [[Vibrio cholerae]] should generally not be refrigerated, as cold temperatures can reduce organism viability.
*   **Use of Transport Media**: If a delay in transport or processing is inevitable, the specimen must be inoculated into an appropriate transport medium to prevent overgrowth by commensal flora and preserve the viability of the pathogen.

#### Recommended Transport Media
| Suspected Pathogen | Recommended Transport Media | Special Considerations |
| :--- | :--- | :--- |
| **Most Enteric pathogens** (e.g., [[Typhoid\|Salmonella]], Campylobacter) | Cary-Blair medium | The best universal transport medium for stool pathogens. |
| **Shigella species** | Sach's buffered glycerol saline (pH 7.0–7.4) | Alkaline transport media used for vibrios are highly inhibitory to [[Shigella]]. |
| **Vibrio cholerae** | Venkatraman-Ramakrishnan medium (VR medium), Alkaline peptone water (APW), or Autoclaved sea water | Vibrio thrives in high pH (alkaline) environments. |

*Mnemonic for Vibrio Transport Media:* **V**ery **A**ctive **C**holera
*   **V** = Venkatraman-Ramakrishnan medium
*   **A** = Alkaline peptone water
*   **C** = Cary-Blair medium

### Macroscopic and Microscopic Evaluation
Once the sample reaches the lab, initial evaluation involves:
*   **Macroscopic Examination**: Checking for consistency (watery, formed, loose), color, and the presence of gross blood, mucus, or parasitic worms.
*   **Wet mount preparation**: Mixing the stool with saline or Lugol's iodine to detect pus cells, red blood cells, [[macrophages]], and distinguishing parasitic forms.
*   **[[Hanging drop preparation]]**: Used for liquid rice-water stools to observe the characteristic darting motility of Vibrio cholerae.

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
