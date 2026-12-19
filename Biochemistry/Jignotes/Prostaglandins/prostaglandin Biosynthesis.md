---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 454
---

# prostaglandin Biosynthesis

### Overview of Prostaglandin Biosynthesis

Prostaglandins (PGs) belong to a larger family of biologically active lipids known as [[eicosanoids]] (20-carbon compounds). They act as potent local hormones (paracrine and autocrine signaling) with a very short half-life and are synthesized in almost all mammalian tissues, with the notable exception of mature [[Red Cells|erythrocytes]]. 

The defining structural feature of a prostaglandin is a 20-carbon skeleton that includes a 5-carbon cyclopentane ring derived from its parent molecule, prostanoic acid. Because they are not stored in cells, they are continuously synthesized on demand from [[Lipid Chemistry\|polyunsaturated fatty acids]] released from [[Cell Membrane|cell membranes]].

### Precursors of Prostaglandins

The biosynthesis of prostaglandins depends on the specific 20-carbon polyunsaturated fatty acid serving as the immediate precursor. The number of carbon-carbon double bonds in the precursor determines the side-chain double bonds (the "series" number) of the resulting prostaglandin.

| Precursor [[Lipids\|Fatty Acid]] | Dietary Origin | Resulting Prostaglandin Series | Major Examples |
| :--- | :--- | :--- | :--- |
| **Dihomo-gamma-linolenic acid** (20:3) | Linoleic acid ($\omega$-6) | **Series 1** (1 double bond) | PGE1, PGF1a |
| **[[Arachidonic acid]]** (20:4) | Linoleic acid ($\omega$-6) | **Series 2** (2 double bonds) | PGE2, PGF2a, PGD2 |
| **Eicosapentaenoic acid** (EPA) (20:5) | $\omega$-3 fatty acids | **Series 3** (3 double bonds) | PGE3, PGF3a |

*Note: The 2-series prostaglandins (derived from arachidonic acid) are the most biologically significant and abundant in humans.*

### Enzymatic Steps in Biosynthesis

> [!warning] Diagram Alert
> flowchart showing the enzymatic conversion of membrane phospholipids to arachidonic acid by phospholipase A2, followed by the cyclooxygenase pathway producing PGG2, PGH2, and subsequent tissue-specific prostaglandins and thromboxanes

#### 1. Release of the Precursor
The rate-limiting step of prostaglandin biosynthesis is the release of the precursor fatty acid from the cellular membrane.
*   Arachidonic acid is typically esterified at carbon-2 of membrane phospholipids, primarily [[phosphatidylinositol]].
*   In response to hormonal, neural, or physical stimuli (and a rise in intracellular [[calcium]]), the enzyme **[[Phospholipases|Phospholipase A2]] (PLA2)** is activated.
*   Phospholipase A2 cleaves the lipid, releasing free arachidonic acid into the cytosol.

#### 2. Oxidative Cyclization by Prostaglandin H2 Synthase
Once released, arachidonic acid enters the [[endoplasmic reticulum]] where it is acted upon by a bifunctional, membrane-bound enzyme known as **Prostaglandin H2 Synthase (PGHS)**, more commonly called **Cyclooxygenase (COX)**. 
This enzyme has two distinct catalytic domains:
*   **Cyclooxygenase activity:** It catalyzes the addition of two molecules of molecular oxygen ($O_2$) and the cyclization of C8-C12 of the arachidonic acid chain. This forms the unstable 9,11-endoperoxide 15-hydroperoxide intermediate known as **Prostaglandin G2 (PGG2)**.
*   **[[Hydroperoxidases|Peroxidase]] activity:** It immediately converts the hydroperoxide group of PGG2 into a hydroxyl group to form **Prostaglandin H2 (PGH2)**. This step specifically requires reduced glutathione as a cofactor.

*Note on Suicide Enzyme Mechanism: Cyclooxygenase is highly unusual because it exhibits self-catalyzed destruction. It acts as a "suicide enzyme," naturally switching off its own activity after a short period, which helps rapidly terminate prostaglandin signaling.*

#### 3. Tissue-Specific Conversions
PGH2 serves as the common branching intermediate for all other prostanoids. Different tissues express different specific synthases/isomerases to convert PGH2 into tissue-specific end products:
*   **[[Blood vessels]] (Endothelium):** Expresses prostacyclin synthase to form **[[Prostacyclin]] (PGI2)**, a potent vasodilator and inhibitor of [[Platelets|platelet aggregation]].
*   **Platelets:** Expresses thromboxane synthase to convert PGH2 into **Thromboxane A2 (TXA2)**, which causes vasoconstriction and promotes platelet aggregation.
*   **[[Kidney]] and [[Spleen]]:** Primarily synthesize **Prostaglandin E2 (PGE2)** and **Prostaglandin F2 alpha (PGF2$\alpha$)**.

### Isoforms of Cyclooxygenase

There are two major isozymes of the cyclooxygenase enzyme (COX-1 and COX-2) that have different regulatory expressions and roles in the body:

| Feature | COX-1 (Constitutive) | COX-2 (Inducible) |
| :--- | :--- | :--- |
| **Expression** | Always present (constitutive) in most tissues. | Inducible; only expressed when stimulated. |
| **Major Locations** | Gastric mucosa, kidney, platelets, vascular endothelium. | [[Macrophages]], [[monocytes]], smooth muscle cells. |
| **Functions** | Physiologic "housekeeping": maintains healthy gastric tissue, renal homeostasis, and normal platelet aggregation. | Pathologic/Defense: Mediates [[inflammation]], [[fever]], and pain. |
| **Inducing Agents** | N/A (always on) | [[Cytokines]] (IL-1), bacterial lipopolysaccharide (LPS), Platelet-Activating Factor. |

### Inhibitors of Prostaglandin Biosynthesis

The biosynthesis of prostaglandins is a major target for anti-inflammatory and analgesic pharmacology.

1.  **Corticosteroids (e.g., [[Cortisol]], Prednisone):** 
    *   *Mechanism:* Stimulate the production of annexin proteins (lipocortins), which strongly inhibit **Phospholipase A2**.
    *   *Result:* Prevents the release of arachidonic acid from the membrane, entirely cutting off the substrate supply for both prostaglandins and [[leukotrienes]]. Additionally, they repress the transcription of the COX-2 gene.
2.  **Nonsteroidal Anti-Inflammatory Drugs (NSAIDs):**
    *   *Mechanism:* Directly target and inhibit the **Cyclooxygenase** (COX) enzyme, preventing the conversion of arachidonic acid to PGG2.
    *   *[[Aspirin#Aspirin|Aspirin]]:* Acts uniquely as an **irreversible inhibitor** by covalently acetylating a key serine residue in the active site of the COX enzyme. It is more potent against COX-1 than COX-2.
    *   *[[Ibuprofen]] / [[Indomethacin]]:* Act as **reversible, competitive inhibitors** of the COX enzyme by mimicking the substrate structure.
3.  **Selective COX-2 Inhibitors (Coxibs):**
    *   *Mechanism:* Selectively inhibit the inducible COX-2 without affecting the housekeeping COX-1.
    *   *Result:* Reduces inflammation and pain without causing gastric ulcers, though they have been associated with increased cardiovascular risk by disturbing the balance between prostacyclin and thromboxane A2.

> **Mnemonic for the Biosynthetic Flow:**
> "**M**any **P**eople **A**lways **C**reate **P**rostaglandins"
> **M**embrane phospholipids $\rightarrow$ **P**hospholipase A2 $\rightarrow$ **A**rachidonic acid $\rightarrow$ **C**yclooxygenase (COX) $\rightarrow$ **P**rostaglandins/Prostanoids.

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
