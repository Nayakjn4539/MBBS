---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 453
---

# Prostaglandins 1

### Chemistry and Structure of Prostaglandins

Prostaglandins (PGs) are a group of 20-carbon compounds that belong to the [[eicosanoids]] family. They act as autocrine and paracrine local hormones.

*   **Parent Compound:** Chemically derived from the hypothetical 20-carbon parent compound, prostanoic acid. 
*   **Core Structure:** Characterized by a 5-carbon cyclopentane ring and two aliphatic side chains. 
*   **Classification:** 
    *   **Letters (A through I):** Based on the substituent groups attached to the cyclopentane ring (e.g., PGE has a keto group at C9 and an OH group at C11, whereas PGF has OH groups at both positions).
    *   **Subscript Numbers (1, 2, or 3):** Corresponds to the number of double bonds in the aliphatic side chains.
        *   **Series 1:** Derived from linoleic acid (1 double bond).
        *   **Series 2:** Derived from [[arachidonic acid]] (2 double bonds). *This is the most common and biologically active series in humans.*
        *   **Series 3:** Derived from eicosapentaenoic acid (EPA) (3 double bonds).

> [!warning] Diagram Alert
> chemical structure of prostanoic acid and the basic cyclopentane ring modifications for PGE and PGF series

### Biosynthesis of Prostaglandins

Prostaglandins are NOT stored in tissues; they are synthesized on demand from precursor fatty acids (primarily arachidonic acid) stored in cell membrane [[phospholipids]].

1.  **Release of Precursor:** [[Phospholipases|Phospholipase A2]] cleaves membrane phospholipids to release free arachidonic acid. This is the rate-limiting step.
2.  **Oxidative Cyclization:** The enzyme Prostaglandin H synthase, commonly known as Cyclooxygenase (COX), acts on arachidonic acid. 
    *   *COX Activity:* Adds two molecules of oxygen to form the unstable intermediate **PGG2**.
    *   *Peroxidase Activity:* Converts PGG2 into **PGH2**, the immediate precursor for all other prostanoids.
3.  **Tissue-Specific Isomerization:** PGH2 is converted by cell-specific synthases into the final products like PGE2, PGF2α, PGD2, PGI2 ([[prostacyclin]]), or TXA2 ([[thromboxanes]]).

#### Isoenzymes of Cyclooxygenase (COX)

| Feature | COX-1 (Constitutive) | COX-2 (Inducible) |
| :--- | :--- | :--- |
| **Expression** | Present constantly in most tissues (stomach, kidneys, platelets). | Induced by inflammatory signals, [[Cytokines\|cytokines]], and growth factors. |
| **Primary Role** | Tissue homeostasis, gastric mucosa protection, renal function, platelet aggregation. | Mediates inflammation, pain, and fever. |

### Mechanism of Action

Prostaglandins exert their effects by binding to specific plasma membrane [[G-protein coupled receptors]] (GPCRs) on target cells. 
*   **PGEs and PGIs:** Generally activate adenylate cyclase, leading to an increase in intracellular [[Adenylyl Cyclase-cAMP System|cAMP]].
*   **PGFs and TXA2:** Often decrease cAMP or utilize [[calcium]]/inositol triphosphate (IP3) as second messengers to increase intracellular calcium.

### Biological Functions and Organ-Specific Effects

*   **Cardiovascular System & Hemostasis:**
    *   **PGE and PGA:** Act as potent vasodilators, causing a fall in systemic blood pressure.
    *   **PGI2 (Prostacyclin):** Synthesized by vascular endothelium; causes vasodilation and *inhibits* platelet aggregation (prevents [[thrombosis]]).
    *   **TXA2 (Thromboxane A2):** Synthesized by platelets; causes vasoconstriction and *promotes* platelet aggregation. 
*   **Inflammatory Response, Pain, and Fever:**
    *   **PGE1 and PGE2:** Mediate inflammation by increasing capillary permeability (causing redness, swelling, and edema). They also sensitize nerve endings to pain mediators like [[histamine]] and [[bradykinin]].
    *   **PGE2 in the Hypothalamus:** Acts on the thermoregulatory center to elevate body temperature (fever).
*   **Gastrointestinal Tract:**
    *   **PGE1, PGE2, and PGI2:** Suppress gastric acid and pepsin secretion, while stimulating protective mucus and bicarbonate production. 
    *   Increase intestinal motility (can cause diarrhea as a side effect).
*   **Reproductive System:**
    *   **PGF2α and PGE2:** Strongly stimulate uterine smooth muscle contraction. Used therapeutically for the induction of labor and medical termination of pregnancy.
    *   **PGF2α:** Causes luteolysis (regression of the [[corpus luteum]]).
*   **Respiratory System:**
    *   **PGEs:** Relax bronchial smooth muscle (bronchodilation).
    *   **PGFs and Leukotrienes:** Contract bronchial smooth muscle (bronchoconstriction).
*   **Renal System:**
    *   **PGE2 and PGI2:** Increase renal plasma flow and glomerular filtration rate (GFR), promoting diuresis and natriuresis.
*   **Central Nervous System:**
    *   **PGD2:** Functions as a potent sleep-promoting substance.

> **Mnemonic to remember PGE2 effects:** **"PGE2"**
> **P**ain sensitization & **P**rotects gastric mucosa
> **G**FR increase (renal vasodilation)
> **E**rythema, Edema, & Elevates temperature (Fever)
> **2** contract the Uterus (Labor induction)

### Inhibitors of Prostaglandin Synthesis

> [!warning] Diagram Alert
> flowchart showing the sites of action of phospholipase A2 inhibitors and cyclooxygenase inhibitors on the arachidonic acid cascade

| Inhibitor Class | Drug Examples | Mechanism of Action | Clinical Application |
| :--- | :--- | :--- | :--- |
| **Corticosteroids** | Hydrocortisone, Prednisone | Inhibits Phospholipase A2 (prevents release of arachidonic acid). | Powerful systemic anti-inflammatory agents. |
| **NSAIDs** | Aspirin, Ibuprofen, Indomethacin | Competitively inhibits Cyclooxygenase (COX). *Aspirin irreversibly acetylates COX.* | Antipyretic, analgesic, anti-inflammatory; low-dose Aspirin is antithrombotic. |
| **Selective COX-2 Inhibitors** | Celecoxib | Selectively inhibits COX-2 without disrupting COX-1 gastric protection. | Management of arthritis and chronic pain with lower GI bleeding risk. |

### Degradation and Metabolism

*   **"Suicide Enzyme" Property:** Cyclooxygenase switches off its own prostaglandin synthesis by self-catalyzed destruction, limiting continuous uncontrolled PG production.
*   **Enzymatic Inactivation:** PGs have an extremely short half-life (seconds to minutes) and are NOT stored. They are rapidly inactivated in the lungs and liver by **15-hydroxyprostaglandin dehydrogenase** and **13-PG reductase**, rendering them biologically inactive before urinary excretion.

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
