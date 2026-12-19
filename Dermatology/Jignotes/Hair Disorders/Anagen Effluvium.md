---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 206
---

# Anagen Effluvium

### Definition
Anagen effluvium is a non-cicatricial (non-scarring) form of diffuse hair loss that occurs due to an acute and severe injury to the rapidly dividing cells of the hair matrix. It results in the abrupt shedding of hairs that are in the active growth phase, known as the anagen phase. 

### Etiology 
The condition is almost exclusively triggered by intense toxic, chemical, or physical insults to the body. The most common causes include:
*   **[[Germ cell tumours of ovary#Chemotherapy|Chemotherapy]] / cancer chemotherapeutic agents**: 
    *   [[Antimetabolites]]
    *   [[Alkylating agents]]
    *   Mitotic inhibitors
    *   Specifically notable agents: [[Doxorubicin]], [[nitrosoureas]], and [[cyclophosphamide]].
*   **[[Breast - Radiotherapy|Radiotherapy]]**: Targeted radiation can halt the rapid division of cells within the hair follicle.

*Mnemonic to remember the main culprits of Anagen Effluvium:* **C.A.R.D.**
*   **C**yclophosphamide
*   **A**lkylating agents / **A**ntimetabolites
*   **R**adiotherapy
*   **D**oxorubicin

### Pathogenesis
The biological mechanism of anagen effluvium revolves around the disruption of normal cellular replication:
1.  **Toxic Insult**: Chemotherapy or radiotherapy acts systemically or locally on all rapidly dividing cells, which inadvertently targets the highly proliferative cells of the hair matrix.
2.  **Mitotic Arrest**: There is a temporary shutdown or severe reduction in the mitotic activity of the matrix. 
3.  **Shaft Deformity**: The arrest of hair growth leads to a prominent narrowing or tapering of the hair shaft, resulting in characteristic Pohl-Pinkus constrictions.
4.  **Dystrophic Anagen**: The weakened, malformed hair shaft constitutes a dystrophic anagen state. 
5.  **Hair Shaft Fracture**: Due to extreme structural fragility, the hair fractures at the level of the skin canal and is subsequently shed. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of anagen effluvium from toxic insult to hair shaft fracture

### Clinical Features
*   **Rapid Onset**: Hair loss typically becomes clinically apparent within **1 to 4 weeks** (or 1 to 2 months with certain high-dose regimens) following the toxic insult.
*   **Extent of Shedding**: Loss tends to be diffuse and severe but is rarely complete. 
*   **Specific Hair Sparing**: Only anagen hairs are affected. Because approximately 10% of human scalp hair is resting in the telogen phase (which lacks an active, replicating matrix), these hairs are spared from the insult. 
*   **Reversibility**: Hair loss is usually temporary and completely reversible once the offending agent is discontinued, though rare instances of permanent [[Alopecia Areata|alopecia]] have been documented.

### Investigations
*   **Trichogram (Hair Pluck Test)**: Microscopic examination of plucked hairs is highly diagnostic. It reveals predominantly anagen hairs displaying **tapered fractures** (broken, thinned out proximal ends).

### Differential Diagnosis: Anagen vs. Telogen Effluvium

| Feature | Anagen Effluvium | [[Telogen Effluvium]] |
| :--- | :--- | :--- |
| **Onset after Trigger** | Fast: 1 to 4 weeks | Delayed: Around 3 months |
| **Pathology** | Toxic arrest of the hair matrix leading to hair shaft fracture | Premature transition of hair follicles into the telogen phase |
| **Common Triggers** | Chemotherapy, radiotherapy | Systemic stressors (e.g., severe infections like malaria/typhoid, surgery, post-pregnancy) |
| **Microscopic Finding** | Dystrophic anagen hairs with tapered fractures | Normal club-shaped telogen hairs |
| **Shedding Volume** | Massive (up to 90% of scalp hair affected) | Moderate (diffuse thinning, rarely exceeding 30-50% loss) |

### Prognosis and Management
*   **Spontaneous Resolution**: The condition is highly self-limiting. The hair follicle typically resumes normal mitotic activity upon the cessation of chemotherapy or radiotherapy.
*   **Patient Education**: The primary role of the physician is to reassure the patient that the alopecia is an expected adverse effect of their antineoplastic treatment and that the hair will almost always regrow. 
*   **Cosmetic Camouflage**: Recommend the use of cranial prostheses (wigs), scarves, or hats to manage the psychosocial impact of rapid hair loss during active cancer treatment.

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
