---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 457
---
### The Lipoxygenase Pathway

The lipoxygenase pathway is a major cascade in the metabolism of [[arachidonic acid]], responsible for the synthesis of linear [[eicosanoids]] including [[leukotrienes]] (LTs), hydroxyeicosatetraenoic acids (HETEs), and [[lipoxins]] (LXs). Unlike the [[cyclooxygenase pathway]] that produces cyclic compounds (prostaglandins and thromboxanes), this pathway yields linear aliphatic molecules that act as potent local hormones (paracrine signaling), primarily mediating allergic and inflammatory responses.

#### Key Steps in Biosynthesis

> [!warning] Diagram Alert
> Flowchart of the Lipoxygenase Pathway showing Arachidonic Acid conversion to 5-HPETE, and subsequent branching into LTB4, the Cysteinyl Leukotrienes (LTC4, LTD4, LTE4), and Lipoxins

1.  **Substrate Release:** Arachidonic acid is liberated from the $sn-2$ position of membrane [[phospholipids]] (usually [[phosphatidylinositol]]) by the action of phospholipase A2.
2.  **Oxygenation:** The enzyme 5-lipoxygenase (5-LOX)—a mixed-function oxidase of the cytochrome P450 family found predominantly in [[Functions of Blood|leukocytes]], mast cells, and [[macrophages]]—acts on arachidonic acid. 
    *   This step requires the assistance of the 5-lipoxygenase activating protein (FLAP), an arachidonic acid transfer protein that presents the substrate to 5-LOX at the nuclear membrane.
3.  **Formation of 5-HPETE:** 5-LOX catalyzes the addition of a hydroperoxy group to form the unstable intermediate 5-hydroperoxyeicosatetraenoic acid (5-HPETE).
4.  **Formation of Leukotrienes:** 
    *   5-HPETE is dehydrated to yield Leukotriene A4 (LTA4), which contains an epoxide ring and three conjugated double bonds.
    *   **Branching:**
        *   LTA4 is hydrolyzed to form Leukotriene B4 (LTB4).
        *   Alternatively, LTA4 undergoes conjugation with [[glutathione]] to form Leukotriene C4 (LTC4). Successive cleavage of glutamate and glycine from LTC4 yields Leukotriene D4 (LTD4) and Leukotriene E4 (LTE4), respectively. 
5.  **Formation of Lipoxins:** Sequential actions of 15-LOX and 5-LOX (or 12-LOX) on arachidonic acid generate lipoxins (e.g., Lipoxin A4 and Lipoxin B4). 

#### Major Products and Their Physiologic Functions

| Eicosanoid Product | Primary Cellular Source | Major Biological Actions |
| :--- | :--- | :--- |
| **Leukotriene B4 (LTB4)** | [[Leukocyte Classification#Neutrophils\|Neutrophils]], Macrophages | Potent chemotactic agent for neutrophils. Promotes adhesion of [[Functions of Blood\|white blood cells]] to endothelium and triggers release of [[Lysosomes#Lysosomal Enzymes\|lysosomal enzymes]]. |
| **Cysteinyl Leukotrienes (LTC4, LTD4, LTE4)** | Mast cells, [[Eosinophil Structure and Function\|Eosinophils]], [[Basophils]] | Intense bronchoconstriction, vasoconstriction, and increased vascular permeability. Component of the slow-reacting substance of anaphylaxis (SRS-A). |
| **Lipoxins (LXA4, LXB4)** | Leukocytes interacting with [[platelets]] | **Anti-inflammatory** mediators. Inhibit [[angiogenesis]], promote clearance of pulmonary edema, and counteract the actions of pro-inflammatory leukotrienes. |

> **Mnemonic for Leukotriene B4:**
> **LTB4** brings the **B**oys (Neutrophils) **B**efore the battle! (Helps you remember it is the major *chemotactic* agent that calls inflammatory cells to the site).

#### Pharmacological Regulation and Enzyme Inhibition

Understanding the pharmacological control of the lipoxygenase pathway is highly tested, particularly in contrast to the cyclooxygenase pathway.

*   **Inhibited by Corticosteroids:** Steroidal anti-inflammatory drugs (e.g., [[cortisol]], prednisone) inhibit phospholipase A2, effectively blocking the release of arachidonic acid. Consequently, the synthesis of *both* leukotrienes and prostaglandins is shut down.
*   **NOT Inhibited by NSAIDs:** Drugs like [[aspirin]], [[ibuprofen]], and [[indomethacin]] *only* inhibit cyclooxygenase (COX). They do not affect the lipoxygenase pathway.
*   **Pathway-Specific Inhibitors:**
    *   **[[5-Lipoxygenase inhibitors]]:** Drugs such as Zileuton selectively inhibit the 5-LOX enzyme, halting the production of all leukotrienes. 
    *   **[[Leukotriene receptor antagonists]]:** Drugs such as Montelukast and Zafirlukast specifically block the receptors for cysteinyl leukotrienes in the respiratory tract. Both drug classes are heavily utilized in the management of [[bronchial asthma]].

#### Clinical Correlates 

##### 1. Aspirin-Exacerbated Respiratory Disease (AERD)
Also known as **Aspirin-induced asthma**, this occurs in roughly 10% of asthmatic individuals. When a susceptible patient takes NSAIDs, the cyclooxygenase enzyme is irreversibly or competitively inhibited. Because the COX pathway is blocked, all the available arachidonic acid is "shunted" down the uninhibited lipoxygenase pathway. This results in a massive overproduction of leukotrienes (LTC4, LTD4, LTE4), precipitating severe, sometimes life-threatening bronchoconstriction within 30 minutes to a few hours of drug ingestion.

##### 2. Anaphylactic Shock
During severe allergic hypersensitivity (e.g., bee stings, penicillin allergy), the massive degranulation of mast cells releases large amounts of the cysteinyl leukotrienes (formerly known as the slow-reacting substance of anaphylaxis or SRS-A). These are 100 to 1,000 times more potent than [[histamine]] in inducing airway smooth muscle contraction, leading to the profound and potentially fatal bronchoconstriction and shock seen in [[anaphylaxis]].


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
