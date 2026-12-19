---
status: pending
tags: []
subject: Microbiology
topic: Cestodes
up: 297
---

# Echinococcus Multilocularis

Echinococcus multilocularis is a medically important tapeworm (cestode) that causes alveolar hydatid disease (or multilocular hydatid disease) in humans. It shares many characteristics with *[[Echinococcus granulosus]]* but differs significantly in its host range, cyst morphology, and highly invasive, tumor-like clinical presentation.

---

#### Morphology
*   **Adult Worm:** Morphologically similar to *Echinococcus granulosus* but significantly smaller in size, measuring only **1.2–3.7 mm** in length.
*   **Larval Stage:** The larval form produces a multiloculated, solid cystic structure in host tissues.

#### Life Cycle and Transmission
The life cycle of *Echinococcus multilocularis* is identical in sequence to *Echinococcus granulosus*, but it involves different primary animals. 

| Host Type | Animal Species Involved |
| :--- | :--- |
| **Definitive host** | Foxes and wolves (also dogs and cats) |
| **Intermediate host** | Small wild rodents (e.g., squirrels, voles, mice) |
| **Accidental host** | Man |

*   **Mode of Transmission:** Humans acquire the infection accidentally by ingestion of food or water contaminated with feces from the definitive host containing infective eggs.

> [!warning] Diagram Alert
> flow chart of the life cycle of echinococcus multilocularis showing transmission between foxes and rodents and accidental transmission to humans

---

#### Pathogenesis and Clinical Features
*Echinococcus multilocularis* causes alveolar hydatid disease, a serious condition characterized by the formation of aggressive, metastatic cysts.

*   **Organ Involvement:** The liver is the most common organ affected, accounting for 98% of cases. 
*   **Cyst Morphology:** 
    *   The cysts have multiple locules (cavities) with **no fluid** and no free brood capsules or scolices (they are often sterile cysts in humans).
    *   The cyst appears as a solid, firm mass with an irregular outer layer.
*   **Tumor-like Behavior:** 
    *   Unlike the well-defined unilocular cyst of *E. granulosus*, this cyst mimics a malignant tumor.
    *   It has the ability to migrate rapidly and spread to other organs by direct extension or via the bloodstream and lymphatics. In about 2% of cases, pieces of the endocyst may migrate to the brain and [[Anantomical development of lungs|lungs]].
*   **Virulence Factor:** The rapid invasion and metastatic behavior are facilitated by a surface protein 14-3-3 found on the germinal layer of the parasite.
*   **Symptoms:** Presenting symptoms are similar to those of standard hydatid disease, primarily consisting of [[Chronic Liver Disease|hepatomegaly]] and [[portal hypertension]].

> **Mnemonic for *E. multilocularis* features:**
> Think of **MULTI**:
> **M**alignant-like spread (metastatic and highly invasive)
> **U**ltrasmall adult worm (1.2–3.7 mm)
> **L**iver is the primary target (98%)
> **T**ransmitted by foxes to rodents
> **I**mmuno-assay using Em-18 antigen is specific for diagnosis

---

#### Epidemiology
The disease has a distinct geographic distribution. It is found more frequently in **Russia**, **Kazakhstan**, **China**, **South-Central Europe**, and **North America**.

---

#### Laboratory Diagnosis
Because the lesions mimic [[hepatocellular carcinoma]] or other liver malignancies, accurate laboratory and radiological diagnosis is critical.

**1. Imaging Methods**
*   **[[Ultrasonography]] (USG), [[Computed Tomographyscan|CT scan]], and [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]]** are used to detect the number and size of the cysts, the extension of the lesion, and any calcifications.
*   They typically reveal a solid, irregular mass rather than a simple fluid-filled cyst.

**2. Antibody Detection (Serology)**
*   **Screening Tests:** [[Enzyme-Linked Immunosorbent Assay|ELISA]] using Em2 antigen or recombinant EM-10 antigen. These are sensitive (86–97%) but may yield false-positive results due to cross-reactivity with *Echinococcus granulosus*.
*   **Confirmatory Test:** Western blot using the **Em-18 antigenic fragment** is the gold standard. It is highly sensitive (97%) and highly specific (100%), and importantly, it **does not cross-react** with *E. granulosus*.

**3. Histopathological Diagnosis**
*   **Fine needle aspiration cytology (FNAC)** or biopsy followed by **Periodic Acid Schiff (PAS) staining** can be performed.
*   Microscopy demonstrates the multiloculated sterile cyst and associated tissue [[Tissue Necrosis|necrosis]].

---

#### Treatment and Prevention
*   **Treatment:** The medical and surgical management is similar to that of *E. granulosus*. It requires radical surgical resection of the liver mass where possible, supplemented by prolonged therapy with [[albendazole]] or [[praziquantel]] to halt the invasive growth.
*   **Prevention:** Control relies on treating infected domestic dogs/cats, avoiding contact with wild fox feces, proper washing of forest-foraged berries/vegetables, and improving general personal hygiene.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
