---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 227
---

# Eicosanoids

### Overview of Eicosanoids

Eicosanoids are a diverse, extremely potent group of short-range (paracrine and autocrine) signaling molecules derived from 20-carbon polyunsaturated fatty acids (Greek: *eikosi* = twenty), primarily [[arachidonic acid]].

*   **Nature:** They act locally near their site of synthesis and are not stored in cells.
*   **Half-life:** They have an extremely short half-life and are rapidly metabolized into inactive products. 
*   **Receptors:** Most mediate their biologic actions through plasma membrane [[G Proteins|G protein-coupled receptors]] (GPCRs), altering intracellular levels of [[cyclic AMP]] or [[calcium]].
*   **Functions:** They regulate smooth muscle contraction (intestine, uterus), blood vessel diameter, platelet homeostasis, gastric integrity, and mediate the [[Termination of Acute Inflammatory Response|inflammatory response]], pain, and fever.

### Biosynthesis and Precursors

Arachidonic acid (20:4, $\omega$-6) is the predominant precursor for human eicosanoids. It is stored in the cell membrane as a component of phospholipids, generally [[phosphatidylinositol]]. 

1.  **Release:** [[Phospholipases|Phospholipase A2]] cleaves the membrane phospholipid to release free arachidonic acid.
2.  **Divergence:** The free arachidonic acid acts as the substrate for two major enzymatic pathways:
    *   **[[Cyclooxygenase pathway]] (COX):** Produces cyclic eicosanoids (Prostanoids).
    *   **[[Lipoxygenase pathway]] (LOX):** Produces linear eicosanoids.

> [!warning] Diagram Alert
> flowchart showing membrane phospholipids cleaved by phospholipase A2 to release arachidonic acid which diverges into the cyclooxygenase and lipoxygenase pathways

### Classification of Eicosanoids

#### 1. Prostanoids (Cyclooxygenase Pathway)
Synthesized via the enzyme cyclooxygenase (also known as prostaglandin H synthase), which has both cyclooxygenase and peroxidase activities. Prostanoids contain a central ring structure.

*   **[[Prostaglandins]] (PG):** Contain a 5-carbon cyclopentane ring.
    *   *Nomenclature:* A capital letter (e.g., PGE, PGF) designates the ring substitutions. A subscript number (1, 2, or 3) indicates the number of double bonds in the linear side chains. Naturally occurring, highly active PGs in humans predominantly belong to the "series 2" (derived directly from arachidonic acid).
    *   *Functions:* 
        *   **PGE2:** Vasodilation, relaxation of smooth muscle, induces labor/uterine contractions, protects gastric mucosa, and elevates body temperature (fever) and pain.
        *   **PGF2$\alpha$:** Causes vasoconstriction, bronchoconstriction, and stimulates uterine contractions.

*   **[[Thromboxanes]] (TX):** Contain a 6-membered oxygen-containing (oxane) ring. 
    *   Synthesized by thromboxane synthase, primarily in [[platelets]] (thrombocytes).
    *   *Functions:* Promote severe vasoconstriction and induce platelet aggregation (early steps in blood clotting).

*   **Prostacyclins (PGI):** 
    *   Synthesized by prostacyclin synthase, primarily in the vascular endothelium.
    *   *Functions:* Promote vasodilation and strongly inhibit platelet aggregation.

**Physiologic Antagonism: TXA2 vs. PGI2**
| Feature | Thromboxane A2 (TXA2) | [[Prostacyclin]] (PGI2) |
| :--- | :--- | :--- |
| **Site of Synthesis** | Platelets | Vascular endothelium |
| **Vascular Effect** | Vasoconstriction | Vasodilation |
| **Platelet Effect** | Promotes platelet aggregation | Inhibits platelet aggregation |
| **Overall Role** | Pro-thrombotic | Anti-thrombotic |

#### 2. Linear Eicosanoids (Lipoxygenase Pathway)
Synthesized via lipoxygenase enzymes (e.g., 5-LOX). These compounds lack a ring structure.

*   **[[Leukotrienes]] (LT):** Contain three conjugated double bonds. Synthesized mainly in [[Functions of Blood|leukocytes]], mast cells, and [[macrophages]].
    *   **LTB4:** A highly potent chemotactic agent for [[Leukocyte Classification#Neutrophils|neutrophils]], promoting leukocyte adhesion and release of lysosomal enzymes.
    *   **LTC4, LTD4, LTE4:** Together, these cysteinyl leukotrienes make up the slow-reacting substance of anaphylaxis (SRS-A).
    *   *Functions:* Mediate allergic reactions and pathophysiology of [[asthma]]. They cause intense bronchoconstriction, vasoconstriction, and increased vascular permeability.

> **Mnemonic:** **L**euko**T**rienes = **L**ungs **T**ighten (Bronchoconstriction and asthma mediators).

*   **[[Lipoxins]] (LX):** Contain four conjugated double bonds (tetraenes). Synthesized by the combined action of multiple lipoxygenases.
    *   *Functions:* Act as counter-regulatory compounds (anti-inflammatory). They inhibit [[angiogenesis]], promote clearance of pulmonary edema, and protect against reperfusion injury.

### Pharmacological Inhibition of Eicosanoids

The inhibition of specific steps in eicosanoid synthesis is the mechanism of action for many common drugs.

*   **Corticosteroids (e.g., cortisol):** Inhibit phospholipase A2, cutting off the supply of free arachidonic acid. Thus, they block the synthesis of *both* prostanoids and leukotrienes, acting as profound anti-inflammatory agents. They also inhibit the induction of COX-2.
*   **NSAIDs (Non-steroidal anti-inflammatory drugs):** Inhibit the cyclooxygenase (COX) enzymes, preventing the formation of prostaglandins and thromboxanes. They *do not* inhibit the lipoxygenase pathway.
    *   **[[Aspirin#Aspirin|Aspirin]]:** *Irreversibly* acetylates and inactivates COX-1 and COX-2. Low-dose aspirin prevents heart attacks by reducing thromboxane A2 production in platelets (which lack nuclei and cannot synthesize new enzyme).
    *   **[[Ibuprofen]] and [[Indomethacin]]:** Reversibly inhibit COX enzymes.
*   **COX-2 Selective Inhibitors (e.g., Celecoxib):** Selectively inhibit the inducible COX-2 (associated with inflammation) while sparing the constitutive COX-1 (which protects gastric mucosa), thereby reducing gastrointestinal side effects.

> [!warning] Diagram Alert
> schematic showing corticosteroids inhibiting phospholipase A2 at the top of the cascade, and NSAIDs like aspirin inhibiting cyclooxygenase further down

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
