---
status: pending
tags: []
subject: Microbiology
topic: Introduction To Mycology
up: 233
---

# Special Media Used for Fungus

### Standard Fungal Culture Media

*   **Sabouraud dextrose agar (SDA)**: The most commonly used medium in diagnostic mycology.
    *   **Composition**: Contains peptone (1%) and dextrose (4%).
    *   **pH characteristics**: Has a low pH of 5.0 to 5.6, which naturally inhibits bacterial growth while allowing fungal colonies to form.
    *   *Limitation*: Because of its formulation, it may not support the growth of some highly pathogenic fungi.
*   **Neutral SDA (Emmons' modification)**:
    *   **Composition**: Modifies the original SDA by using neopeptone (1%) and a reduced amount of dextrose (2%).
    *   **pH characteristics**: Adjusted to a neutral pH of 7.2 to better support certain fungal pathogens.

### Enriched Media

These media provide extra nutrients and are used for the cultivation of fastidious fungi.
*   **Brain heart infusion agar (BHI agar)** and **blood agar**: Act as highly [[Culture Media Used for Fungus#Enriched Media|enriched media]] that support the growth of exacting organisms such as *Cryptococcus* and *[[Histoplasmosis|Histoplasma]]*.

### Selective and Differential Media

*   **Niger seed agar** and **bird seed agar**: Specifically used for the selective growth of *Cryptococcus* species.
*   **CHROMagar Candida medium**: Functions as both a selective medium and a differential medium for the speciation of various *[[Candida Albicans|Candida]]* strains based on colony color.
*   **Dermatophyte test medium** and **Dermatophyte identification medium**: Used for the presumptive identification of dermatophytes. These tests rely on a color change in the medium induced by the production of alkali metabolites by the growing fungi.

### Nutritionally Deficient Media

These media deliberately lack certain nutrients to force the fungi to adapt, thereby stimulating the production of characteristic fungal spores.
*   **Corn meal agar** and **rice starch agar**: Deficient media used specifically to stimulate chlamydospore production.
*   **Potato dextrose agar**: Used to stimulate sporulation, which is particularly useful for the microscopic identification of dermatophytes.

### Media Additives

To prevent contamination from bacteria or fast-growing environmental microbes, specific agents can be incorporated into the culture media:
*   **Antibiotics**: Agents such as cycloheximide (actidione), [[chloramphenicol]], and [[gentamicin]] are frequently added to culture media to inhibit unwanted bacterial growth.

> [!warning] Diagram Alert
> Flowchart illustrating the selection of fungal culture media based on the suspected fungal pathogen (e.g., standard isolation vs. fastidious enrichment vs. sporulation induction)

### Summary of Fungal Culture Media

| Culture Medium | Primary Use & Characteristics |
| :--- | :--- |
| **Sabouraud dextrose agar (SDA)** | Standard isolation; low pH (5.0-5.6) naturally inhibits bacteria. |
| **Emmons' modification (Neutral SDA)** | Standard isolation with modified nutrients; neutral pH 7.2. |
| **Brain heart infusion agar / Blood agar** | Enriched medium for fastidious fungi like *Histoplasma* and *Cryptococcus*. |
| **Niger seed agar / Bird seed agar** | Selective isolation for *Cryptococcus*. |
| **CHROMagar Candida medium** | Selective and differential for *Candida* speciation. |
| **Dermatophyte test medium** | Presumptive identification via color change from alkali metabolites. |
| **Corn meal agar / Rice starch agar** | Nutritionally deficient; stimulates chlamydospore production. |
| **Potato dextrose agar** | Stimulates general sporulation, especially in dermatophytes. |

**Fun Mnemonic to Remember Fungal Media:**
"**S**ome **B**irds **C**an **D**igest **P**otatoes"
*   **S**DA (Standard isolation)
*   **B**HI / Bird seed agar (Enriched/Selective)
*   **C**HROMagar / Corn meal agar (Differential/Sporulation)
*   **D**ermatophyte test medium (Presumptive ID)
*   **P**otato dextrose agar (Sporulation)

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
