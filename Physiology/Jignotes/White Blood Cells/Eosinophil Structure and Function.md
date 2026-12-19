---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 480
---

# Eosinophil Structure and Function

[[Eosinophil Structure and Function|Eosinophils]] are specialized granular leucocytes that play a critical role in the immune system, particularly in defending against helminthic parasite infections and mediating allergic reactions such as [[bronchial asthma]]. 

### Structure of Eosinophils

> [!warning] Diagram Alert
> Structure of an eosinophil showing a bilobed nucleus and coarse, brick-red granules in the cytoplasm

*   **Size:** They are approximately the same size as [[Leukocyte Classification#Neutrophils|neutrophils]], generally ranging from 12 to 15 µm in diameter.
*   **Nucleus:** The nucleus is typically **bilobed**, with the two lobes connected by a thick chromatin strand. This distinctive arrangement gives the nucleus an appearance resembling a "pair of spectacles."
*   **Cytoplasm and Granules:** The cytoplasm contains abundant, coarse granules that often encroach upon the nucleus. 
*   **Staining Characteristics:** When stained with Leishman stain or other acidic dyes like eosin, the granules take on a characteristic **brick red color**.

---

### Chemicals Secreted by Eosinophils

Eosinophils store and synthesize a vast array of chemicals that mediate their physiological activities. These secretions are broadly classified into three categories:

| Category | Major Chemicals |
| :--- | :--- |
| **Granule-Derived Chemicals** | Major basic protein (MBP)<br>Eosinophil cationic protein (ECP)<br>Eosinophil peroxidase (EP)<br>Eosinophil-derived neurotoxin (EDN)<br>Lysophospholipase<br>Arylsulphatase<br>Histaminase<br>[[Acid phosphatase]]<br>[[Catalase]]<br>Hexoseaminidase |
| **Cytokines** | [[Interleukins]] (IL-1 to IL-6, IL-8, IL-12)<br>Granulocyte-macrophage colony-stimulating factor (GM-CSF)<br>Transforming growth factors (TGF-α, TGF-β)<br>Tumor necrosis factor-α (TNF-α)<br>Macrophage inhibition factor (MIF) |
| **Lipid-Derived Chemicals** | Leukotriene C<br>[[Platelet activating factor]] (PAF)<br>Prostaglandins (PGE1, PGE2)<br>Thromboxane B2 |

> **Mnemonic:** To easily remember the four specific toxic granule proteins of eosinophils, think of **M-E-E-E**:
> *   **M**ajor basic protein (MBP)
> *   **E**osinophil cationic protein (ECP)
> *   **E**osinophil peroxidase (EP)
> *   **E**osinophil-derived neurotoxin (EDN)

---

### Physiological Functions of Eosinophils

**1. Defense Against Parasitic Infections**
Eosinophils are the primary defense mechanism against large helminthic parasites (which are too large to be engulfed by simple phagocytosis). 
*   They attach themselves to the parasites and release their specific granular contents into the extracellular space.
*   **Major basic protein** and **Eosinophil cationic protein** are highly toxic to adult parasites.
*   **Eosinophil peroxidase** generates reactive oxygen species (when combined with H₂O₂) which increases the lethal toxicity against parasites and pulmonary tissue.

**2. Role in Allergic Reactions and Asthma**
Eosinophils congregate in tissues undergoing allergic reactions (e.g., peribronchial tissues in asthma or nasal mucosa in allergic rhinitis). 
*   They release lipid-derived mediators like **Leukotriene C** and **Platelet activating factor**, which are potent proinflammatory mediators that cause bronchoconstriction and tissue edema.
*   Conversely, they also help *limit* the spread of local inflammatory factors by releasing enzymes like **histaminase** (which breaks down histamine) and **arylsulphatase** (which degrades leukotrienes), thus preventing an unchecked allergic response.

**3. Autocrine Growth and Survival**
Many of the cytokines synthesized by eosinophils (such as IL-3, IL-5, and GM-CSF) act in an autocrine fashion to serve as an **eosinophil growth factor**, promoting their own survival and activation in inflamed tissues.

**4. Neurotoxicity**
**Eosinophil-derived neurotoxin** is a highly glycosylated protein with profound ribonuclease activity. It is notably toxic to neural tissue while largely sparing non-neural tissues of parasites.

---

### Applied Physiology: Alterations in Eosinophil Count

The normal absolute eosinophil count in peripheral blood is typically low, but it can fluctuate significantly in various clinical conditions:

*   **[[Pulmonary Eosinophilia|Eosinophilia]] (Increased count):**
    *   **Allergic conditions:** Bronchial asthma, hay fever, allergic rhinitis, and drug hypersensitivities.
    *   **Parasitic infections:** Especially tissue-invasive helminths (e.g., ascariasis, hookworm, filariasis).
    *   **Skin diseases:** Pemphigus, eczema, and psoriasis.
    *   **Malignancies:** Eosinophilic leukemia, Hodgkin's lymphoma.

*   **Eosinopenia (Decreased count):**
    *   Typically occurs during states of acute stress or the administration of [[Topical and Systemic Corticosteroids|corticosteroids]] and [[epinephrine]], which cause the rapid destruction or margination of eosinophils.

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
