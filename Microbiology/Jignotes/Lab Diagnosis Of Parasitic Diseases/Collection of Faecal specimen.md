---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Parasitic Diseases
up: 265
---

# Collection of Faecal specimen

### Collection of Faecal Specimen in Parasitic Diagnosis

The collection and proper handling of a faecal specimen is the most critical initial step in the [[Alcoholic Ketoacidosis#Laboratory Diagnosis|laboratory diagnosis]] of intestinal parasitic infections. Improper collection or delayed processing can lead to the disintegration of delicate parasitic forms like trophozoites.

#### Specimen Collection Guidelines
*   **Container Specifications**: The stool specimen must be collected in a clean, leak-proof, wide-mouthed container with a tightly fitted screw cap.
*   **Safety Precautions**: Specimens must be handled with standard precautions to avoid acquiring laboratory-acquired infections from the organisms present in the feces.
*   **Timing of Collection**: 
    *   The sample should be collected *before* the administration of any antiparasitic drugs.
    *   It should be collected as close to the onset of clinical symptoms as possible.
    *   Collection must occur before the administration of interfering substances like barium sulfate, kaolin, or bismuth.
*   **Frequency of Collection**: 
    *   A single negative sample does not rule out infection because parasites are shed intermittently.
    *   At least three stool specimens collected on alternate days are considered adequate to establish a diagnosis. 
    *   The third specimen is ideally obtained after the administration of purgatives to increase the yield of parasites.

#### Timeframe for Examination
The maximum allowable time from collection to examination depends heavily on the consistency of the stool specimen. Delays can cause trophozoites to disintegrate, lose their characteristic motility, or mimic artifacts.

| Stool Consistency | Maximum Time for Examination | Predominant Parasitic Form Expected |
| :--- | :--- | :--- |
| **Liquid stool** | Within 15 to 30 minutes | Trophozoites |
| **Semisolid stool** | Within 1 hour | Trophozoites and Cysts |
| **Formed stool** | Up to 24 hours | Cysts and Helminth eggs |

> [!warning] Diagram Alert
> Flowchart illustrating the timeline and processing steps for liquid, semisolid, and formed stool specimens

#### Preservation of Faecal Specimens
If immediate examination is not possible, or if the specimen needs to be transported to a reference laboratory, chemical preservatives are used to maintain the morphology of parasitic cysts, helminth eggs, and larvae. *Note: Refrigeration is generally not recommended for trophozoite preservation.*

Commonly used preservatives include:
*   **10% Formalin**: Excellent for preserving eggs and cysts; compatible with concentration techniques.
*   **Polyvinyl alcohol (PVA)**: Serves as an adhesive and preservative; excellent for preparing permanent stained smears.
*   **Merthiolate-iodine-formalin (MIF)**: Acts as both a fixative and a stain.
*   **Sodium acetate-acetic acid-formalin (SAF)**: Suitable for both concentration and permanent stained smears.

**Mnemonic to remember common stool preservatives:**
**F**ix **P**arasite **M**orphology **S**ecurely
*   **F** = Formalin (10%)
*   **P** = Polyvinyl alcohol (PVA)
*   **M** = Merthiolate-iodine-formalin (MIF)
*   **S** = Sodium acetate-acetic acid-formalin (SAF)

#### Specimens Other Than Stool
For certain intestinal parasites, a standard fecal specimen may not be sufficient or appropriate. Alternative collection methods include:

*   **Perianal swabs**: 
    *   Techniques include the cellophane tape method or the NIH swab.
    *   Primarily used for the detection of [[Enterobius vermicularis]] (pinworm) eggs, which are deposited on the perianal skin.
    *   Also occasionally useful for recovering the eggs of [[Schistosoma mansoni]] and Taenia species.
*   **Duodenal contents**: 
    *   Collected via duodenal intubation or the Entero-test (string test).
    *   Highly useful for detecting parasites residing in the small intestine, such as [[Giardia lamblia]] trophozoites and the larvae of [[Strongyloides stercoralis]].
*   **Rectal exudates and Rectal ulcer tissues**:
    *   Collected during colonoscopy or sigmoidoscopy.
    *   Particularly useful for diagnosing amoebic dysentery caused by [[Entamoeba histolytica]].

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
