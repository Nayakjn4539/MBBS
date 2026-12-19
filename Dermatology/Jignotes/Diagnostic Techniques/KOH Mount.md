---
status: pending
tags: []
subject: Dermatology
topic: Diagnostic Techniques
up: 12
---
# KOH Mount
The Potassium Hydroxide Mount (KOH Mount) is a rapid, simple, and essential bedside office procedure used in dermatology for the cytodiagnosis of various cutaneous infections, primarily to identify fungal elements. 

#### Indications and Specimen Collection
The diagnostic yield of the KOH mount heavily depends on selecting the appropriate site and method for specimen collection.

| **Suspected Condition** | **Specimen Type & Collection Site** | **Collection Technique** |
| :--- | :--- | :--- |
| **[[Tinea capitis]]** | Hair clippings, plucked hairs, and scalp scrapings. | Remove 2 to 3 loose hairs with epilating forceps. |
| **[[Tinea corporis]] / [[Tinea cruris]] / [[Tinea pedis]]** | Skin scrapings from the active advancing border or copious dry scale. | Scrape the surface and border with a blunt knife or the edge of a glass microscope slide. |
| **[[Onychomycosis]]** | Nail clippings and subungual debris. | Collect subungual debris from beneath the nail plate. |
| **[[Candidiasis]]** | Contents of a pustule or vaginal discharge. | Swab or scrape the affected mucosal/skin surface. |
| **Bullous lesions** (e.g., fungal vesicles) | Roof of the blister or scrapings from the underside. | Unroof the bullae and mount the intact roof or scrape its underside. |

#### Step-by-Step Procedure
1. Transfer the collected skin scrapings, hair, or nail specimens onto a clean glass microscope slide.
2. Add 1 to 3 drops of a 10% to 20% potassium hydroxide solution (KOH) over the specimen.
3. Place a coverslip over the specimen and press down firmly to flatten the material.
4. Allow the slide to stand for 10 to 30 minutes to facilitate the dissolution of [[Keratinocytes|keratin]] (maceration). *Note: Nail clippings may require 60 to 90 minutes for adequate clearing.*
5. Gentle heat may be applied to hasten the maceration process. However, care must be taken to avoid boiling, overheating, or completely drying out the KOH.
6. Examine the slide under a microscope with the condenser lens lowered to enhance contrast, and scan for mycelia, fungal hyphae, and spores.

#### Reagent Modifications and Enhancements
To improve the visualization of fungal elements and speed up the diagnostic process, several modifications to the standard KOH solution can be utilized:
*   **Dimethyl sulfoxide (DMSO):** Adding 20% to 40% DMSO to the KOH solution allows for the rapid clearing of keratin without the need for heating.
*   **Chlorazol black E dye:** Adding 100 mg of this dye to 10 mL of DMSO and mixing it with a 5% aqueous KOH solution helps stain and highlight the fungus.
*   **Parker blue-black ink:** Mixed in a 1:1 ratio with 20% KOH to accentuate fungal structures like those seen in [[Pityriasis versicolor]].
*   **Chicago sky blue 6B:** A 1% solution mixed with 8% KOH can also be used to highlight organisms.
*   **India ink:** In cases of suspected [[Cryptococcosis]], after placing a drop of 10% KOH on one half of the coverslip, 1 drop of India ink can be added to the other half to demonstrate the organism's capsule.

*Mnemonic:* To remember the role of DMSO in KOH mounts: **DMSO** = **D**issolves **M**aterial **S**o **O**uickly (speeds up keratin clearing without heat).

#### Microscopic Findings and Clinical Correlates
The morphological appearance of the organisms under the KOH mount provides critical clues to the underlying dermatological disease.

*   **Dermatophytosis (Tinea infections):** Appears as refractile, branching, septate tube-like structures (fungal hyphae) and spores.
*   **Pityriasis versicolor (Tinea versicolor):** Displays a mixture of short, thick, branched hyphae and numerous round spores. This classic presentation is widely referred to as the **"spaghetti and meatballs appearance"**.
*   **Candidiasis:** Characterized by elongated, sausage-shaped structures known as pseudohyphae alongside budding yeast cells.
*   **[[Chromoblastomycosis]]:** Presents as round, brown, thick-walled structures known as medlar bodies, sclerotic bodies, or copper penny bodies.

> [!warning] Diagram Alert
> Microscopic morphology of various fungal pathogens in a KOH mount, illustrating "spaghetti and meatballs" of Pityriasis versicolor, septate branching hyphae of Dermatophytes, pseudohyphae of Candida, and copper penny bodies of Chromoblastomycosis.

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
