---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 286
---

# Cyclospora

### General Overview of Cyclospora

Cyclospora cayetanensis is a medically important protozoan belonging to the group of coccidian parasites (Sporozoa). It is primarily recognized as an opportunistic parasite that causes significant gastrointestinal disease, particularly in immunocompromised hosts such as those with [[HIV  AIDS|HIV/AIDS]].

### Classification
* **Kingdom:** Protozoa
* **Sub-group:** Sporozoa / Coccidia
* **Species:** *Cyclospora cayetanensis*

### Epidemiology and Transmission
* **Source of Infection:** It is predominantly a **food and water-borne** pathogen.
* **Life Cycle:** It has a **direct life cycle** (simple life cycle), meaning it completes its entire developmental cycle within a single host without the need for an intermediate vector.
* **Definitive Host:** Man is the only required host for the parasite's life cycle.

> [!warning] Diagram Alert
> Flowchart depicting the direct life cycle of Cyclospora cayetanensis from ingestion of contaminated food and water to the excretion of unsporulated oocysts in human feces

### Clinical Manifestations
* **Primary Disease:** It causes gastroenteritis, typically presenting with watery [[Epidemiology & control of acute diarrheal disease|diarrhea]].
* **Target Population:** While it can cause self-limiting diarrheal diseases in healthy individuals, it produces severe, chronic, and debilitating diarrhea in HIV positive patients and other individuals with severely depressed immune systems.

### Laboratory Diagnosis
The diagnosis of a Cyclospora infection relies heavily on the morphological identification of its infective and diagnostic forms in fecal samples.

* **Specimen:** Stool sample.
* **Diagnostic Form:** The oocyst is the morphological form excreted in the feces and detected under the microscope.
* **Staining Technique:** Cyclospora is an acid-fast parasite. 
    * **Method:** Modified acid-fast staining (a variation of the Ziehl-Neelsen stain) is the standard method for its detection.
    * **Decolorizer:** **1% sulfuric acid** ($H_2SO_4$) is specifically used for the decolorization step when staining for Cyclospora (this is significantly weaker than the 20% or 25% $H_2SO_4$ used for *Mycobacterium tuberculosis*).
    * **Appearance:** The oocysts retain the primary stain and appear as red or pink spherical bodies against a contrasting blue or green background.

> [!warning] Diagram Alert
> Microscopic view of Cyclospora oocysts under modified acid-fast stain showing red-pink spherical structures against a blue background

### Comparison of Acid-Fast Parasites
To distinguish *Cyclospora* from other parasites that share similar staining properties and clinical presentations (especially in HIV patients):

| Parasite | Host Requirement | Disease Manifestation | Staining Property |
| :--- | :--- | :--- | :--- |
| *Cyclospora* | Single host (man) | Diarrhea / Gastroenteritis | Acid-fast (1% $H_2SO_4$) |
| *[[Cryptosporidium]]* | Single host | Diarrhea / Gastroenteritis | Acid-fast (1% $H_2SO_4$) |
| *[[Isospora]]* | Single host | Diarrhea / Gastroenteritis | Acid-fast (1% $H_2SO_4$) |
| *Microsporidia* | Opportunistic / Varying | Enteric infections | Acid-fast (1% $H_2SO_4$) |

> **Mnemonic to remember Acid-Fast Parasites causing Diarrhea in HIV:**
> **C**olons **C**an **I**rritate **M**e
> * **C** = *Cryptosporidium*
> * **C** = *Cyclospora*
> * **I** = *Isospora* (now *Cystoisospora*)
> * **M** = *Microsporidia*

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
