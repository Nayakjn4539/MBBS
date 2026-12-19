---
status: pending
tags: []
subject: Physiology
topic: Eosinophils
up: 452
---

# Eosinophils in Allergy

Eosinophils are specialized granular leucocytes that play a pivotal and dual role in the body's defense mechanisms, specifically concerning allergy, [[bronchial asthma]], and helminthic parasite infections. They migrate from the bloodstream into tissues to modulate localized inflammatory responses.

#### Mechanism of Recruitment and Migration
*   **Chemotaxis:** Eosinophils exhibit highly targeted endothelial cell adhesion and chemotaxis to migrate into inflamed tissues. 
*   **Chemoattractants:** Migration is primarily driven by specific chemoattractants, most notably the Eosinophil chemotactic factor of anaphylaxis (ECF-A). 
*   **Source of ECF-A:** In humans, ECF-A is a tetrapeptide selectively released by [[basophils]] and mast cells during anaphylactic and allergic reactions, which directly facilitates the tissue accumulation of eosinophils at the site of the allergic reaction.

> [!warning] Diagram Alert
> Flowchart illustrating mast cell degranulation releasing ECF-A, leading to eosinophil chemotaxis, tissue infiltration, and subsequent release of eosinophil granular contents

#### Secretory Products of Eosinophils
Eosinophils mediate their physiological and pathological actions via three main categories of secreted chemicals: granule-derived chemicals, [[Cytokines|cytokines]], and lipid-derived chemicals. 

**1. Granular Contents**
The coarse, brick-red granules of eosinophils contain a variety of highly active proteins and enzymes:
| Granular Chemical | Primary Action / Characteristics |
| :--- | :--- |
| **Major basic protein (MBP)** | Highly toxic to parasites, pneumocytes, and respiratory [[Simple diffusion\|epithelial cells]]. Activates [[platelets]], basophils, and mast cells. |
| **Eosinophil peroxidase (EP)** | Toxic to tissues and parasites; toxicity heavily increases when combined with [[Hydrogen Peroxide as Disinfectant\|hydrogen peroxide]] ($H_2O_2$). Activates platelets and mast cells. |
| **Eosinophil cationic protein (ECP)** | A potent toxin involved in tissue damage and parasite destruction. |
| **Eosinophil-derived neurotoxin (EDN)** | A glycosylated protein with striking ribonuclease activity; highly toxic to neural tissue but non-toxic to non-neural parasite tissues. |
| **Lysophospholipase** | Constitutes approximately 10% of total eosinophil proteins. |
| **Histaminase** | An enzyme that actively degrades [[histamine]]. |
| **Arylsulphatase-B** | An enzyme that partakes in the inactivation of [[leukotrienes]] and regulates [[inflammatory reactions]]. |
| **Other Enzymes** | Phospholipase D, [[Acid phosphatase]], and [[Catalase]]. |

**2. Cytokines**
Though synthesized outside the granules, cytokines are stored within them and released upon activation:
*   **[[Interleukins]]:** IL1-6, IL8, and IL12. (IL3, IL5, and GM-CSF act in an autocrine fashion as an eosinophil growth factor).
*   **Granulocyte-macrophage colony-stimulating factor (GM-CSF)**.
*   **Macrophage inhibition factor (MIF):** Plays a role in the genesis of adult respiratory distress syndrome.
*   **Transforming growth factors (TGF $\alpha$ & $\beta$):** Play a role in epithelial cell growth and [[Wound Healing and Tissue repair|wound healing]].
*   **Tumor necrosis factor-alpha (TNF-$\alpha$)**.

#### Dual Role in Allergic Reactions
Eosinophils serve a paradoxical role in allergic reactions, acting both to dampen the allergic response and propagating tissue damage in chronic allergic conditions like bronchial asthma.

**Protective / Moderating Role:**
*   Once attracted to the site of an allergic reaction by ECF-A, eosinophils help prevent the excessive spread of local inflammation.
*   They release **histaminase**, which breaks down the pro-inflammatory histamine released by mast cells and basophils.
*   They release **arylsulphatase-B** and other enzymes to degrade leukotrienes and other lipid mediators, thereby mitigating the intensity of the anaphylactic response.

**Pathological Role (Asthma and Hyper-reactivity):**
*   During an allergic response in the lungs (e.g., to inhaled allergens or parasite infestations), eosinophils release massive amounts of **Major basic protein (MBP)** and **Eosinophil peroxidase (EP)**.
*   These proteins are highly toxic to the pneumocytes and the epithelium of the respiratory tract.
*   MBP damages the local pulmonary tissue and crucially makes the bronchial tree hyper-responsive to bronchoconstrictors. This hyper-reactivity is the hallmark pathophysiological mechanism underlying [[asthma]]-like symptoms and chronic bronchial asthma.

> **Mnemonic:** To remember how Eosinophils control allergic severity, remember they call a **HALT** to inflammation:
> **H** - Histaminase (degrades histamine)
> **A** - Arylsulphatase (degrades leukotrienes)
> **L** - Lysophospholipase
> **T** - Toxic proteins (MBP, ECP, EP - which unfortunately cause tissue damage)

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
