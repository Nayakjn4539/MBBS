---
status: pending
tags: []
subject: Physiology
topic: White Blood Cells
up: 481
---

# Eosinophils and Allergy

### Structure and Overview of [[Eosinophil Structure and Function|Eosinophils]]

Eosinophils are granular leucocytes that share a similar size with [[Leukocyte Classification#Neutrophils|neutrophils]]. They are considered a primary line of defense in the body against allergy and various parasitic infections. 

*   **Staining Characteristics:** In a blood smear stained with Leishman stain, they exhibit coarse, brick-red granules.
*   **Nuclear Morphology:** The nucleus is typically bilobed, with the lobes separated by a thick chromatin strand. This unique configuration gives the nucleus the appearance of a pair of spectacles.

> [!warning] Diagram Alert
> A drawing showing the microscopic structure of an eosinophil highlighting its spectacle-shaped bilobed nucleus and cytoplasm packed with coarse granules

### Chemicals Secreted by Eosinophils

Eosinophils are packed with potent mediators that mediate a variety of physiological and pathological responses. Their secretions are broadly classified into three major categories.

| Category | Secreted Chemicals |
| :--- | :--- |
| **Granule Proteins** | Major basic protein (MBP), Eosinophil cationic protein (ECP), Eosinophil-derived peroxidase (EP), Eosinophil-derived neurotoxin (EDN) |
| **Cytokines** | [[Interleukins]] ([[Cytokines\|IL-1]] to IL-6, IL-8, [[Interleukins\|IL-12]]), Granulocyte-macrophage colony-stimulating factor (GM-CSF), Macrophage inhibition factor (MIF), Transforming growth factor (TGF-α, TGF-β), Tumor necrosis factor (TNF-α) |
| **Lipid-derived Chemicals** | Leukotriene C, [[Platelet activating factor]], Prostaglandins (PGE1, PGE2), Thromboxane B2 |

*Mnemonic to remember the four specific granule proteins:* 
**M**any **E**osinophils **P**oison **N**ematodes 
(**M**ajor basic protein, **E**osinophil cationic protein, **P**eroxidase, **N**eurotoxin)

### Role of Eosinophils in Allergy and Defense

The defense mechanisms and tissue effects of eosinophils are largely mediated by the release of their granular contents and [[Cytokines|cytokines]] upon activation.

*   **Major basic protein (MBP):** Highly toxic to adult parasites (such as helminths/worms). However, it is also toxic to pneumocytes and the epithelial cells of the respiratory tract.
*   **Eosinophil-derived peroxidase (EP):** Toxic to both adult parasites and pulmonary tissue. Its toxicity is significantly amplified when it combines with [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] (H2O2). EP also activates [[platelets]], [[basophils]], and mast cells, further driving the allergic cascade.
*   **Eosinophil-derived neurotoxin (EDN):** A glycosylated protein exhibiting striking ribonuclease activity. It is specifically toxic to the neural tissue of parasites, but generally non-toxic to their non-neural tissues.
*   **Autocrine Regulation:** Certain cytokines synthesized and stored in the granules, such as IL-5, IL-3, and GM-CSF, act as an **eosinophil growth factor** in an autocrine fashion to sustain the eosinophil lifespan and activity.
*   **Chemotaxis:** Eosinophils are drawn to the site of inflammation or allergy by eotaxin, a potent chemoattractant secreted by alveolar cells and the myocardium. 

### Pathophysiological and Clinical Correlates

**1. [[Bronchial Asthma]] and Airway Hyper-responsiveness**
While eosinophils combat invading parasites, their secretions cause significant collateral damage to host tissues in allergic states. Major basic protein (MBP) makes the bronchial tree hyper-responsive to bronchoconstrictors. This hyper-responsiveness is a hallmark mechanism in the pathogenesis of bronchial asthma and other allergic pulmonary diseases.

**2. Parasite-Induced [[Asthma]]**
In clinical scenarios involving severe worm infestations, the massive release of MBP and EP intended to kill the parasites leads to collateral lung toxicity. This often causes patients to present with asthma-like respiratory symptoms. 

**3. [[Acute Respiratory Distress Syndrome|Adult Respiratory Distress Syndrome]] (ARDS)**
Macrophage inhibition factor (MIF), a cytokine secreted by eosinophils, has been implicated in the genesis and progression of adult respiratory distress syndrome.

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
