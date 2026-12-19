---
status: pending
tags: []
subject: Physiology
topic: Calcium And Phosphate Metabolism
up: 939
---

# Intracellular Calcium Pool

### Overview of the Intracellular Calcium Pool
While 99% of total body [[calcium]] is stored in bones and teeth, approximately 1% is located in the [[Chemical acid-base buffer systems|intracellular fluid]] (ICF). Despite this small percentage, the **intracellular calcium pool** is tightly regulated and compartmentalized, serving as a vital second messenger for processes such as [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]], [[hormone secretion]], neurotransmitter release, and cell division. 

### Compartmentalization and Concentrations
To maintain optimal cellular function and prevent toxicity, intracellular calcium is strictly partitioned between the free cytosolic space and intracellular storage organelles.

*   **Free Cytosolic Calcium:** At rest, the free calcium concentration in the cytoplasm is maintained at an extremely low level of approximately **100 nmol/L (100 nM)**. 
*   **Extracellular Gradient:** The interstitial fluid possesses a calcium concentration of roughly 1.2 mmol/L. This creates a massive (12,000 to 18,000-fold) inwardly directed concentration and electrical gradient.
*   **Sequestered Calcium:** The majority of intracellular calcium is not free but is actively sequestered inside organelles at high concentrations (100,000 to 1,200,000 nmol/L) or buffered by intracellular proteins. 
    *   **Primary Storage Organelles:** The [[endoplasmic reticulum]] (ER) and the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR) in muscle cells.
    *   **Secondary Storage:** The [[mitochondria]] also act as a significant calcium sink, especially when cytosolic levels rise pathologically.

> [!warning] Diagram Alert
> A cellular diagram illustrating the steep calcium gradient across the cell membrane, highlighting intracellular calcium storage within the endoplasmic reticulum and mitochondria, along with the location of SERCA, PMCA, and NCX pumps

### Maintenance of Low Cytosolic Calcium
The resting state of the cell (low free cytosolic calcium) is maintained by a combination of primary and secondary active transport mechanisms that constantly clear calcium from the cytosol.

| Transporter / Pump | Location | Mechanism of Action |
| :--- | :--- | :--- |
| **Plasma Membrane Ca²⁺-ATPase (PMCA)** | [[Cell membrane]] | Primary active transport; utilizes ATP to pump calcium out of the cell against its massive concentration gradient. |
| **3Na⁺/Ca²⁺ Exchanger (NCX1)** | Cell membrane | Secondary active transport; utilizes the inwardly directed Na⁺ gradient (established by the Na⁺/K⁺ pump) to extrude 1 Ca²⁺ ion in exchange for 3 Na⁺ ions entering the cell. |
| **SERCA pump** | Sarcoplasmic reticulum / Endoplasmic reticulum membrane | Primary active transport; pumps free cytosolic calcium into the SR/ER for storage. |

*Mnemonic to remember mechanisms keeping free cytosolic calcium low:* 
**C-A-M-P-S**
**C**alcium-binding proteins (buffer free Ca²⁺)
**A**TPase on plasma membrane (PMCA)
**M**itochondria (takes up excess Ca²⁺)
**P**lasma membrane exchanger (NCX)
**S**ERCA pump (sequesters Ca²⁺ in ER/SR)

### Mechanisms of Intracellular Calcium Mobilization
To utilize the intracellular calcium pool for cellular signaling or muscle contraction, calcium must be rapidly mobilized from the sarcoplasmic reticulum/endoplasmic reticulum into the cytosol. This is achieved via specialized ligand-gated channels:

1.  **Ryanodine Receptors (RYR):**
    *   Predominantly found in the SR of skeletal muscle and [[cardiac muscle]].
    *   In skeletal muscle, they are mechanically coupled to dihydropyridine receptors (DHPR) in the T tubules.
    *   In cardiac and smooth muscle, they open in response to small amounts of entering extracellular calcium, a process known as **calcium-induced calcium release (CICR)**.
2.  **Inositol 1,4,5-trisphosphate (IP3)-gated Ca²⁺ channels:**
    *   Found on the ER/SR membrane of many cell types, prominently in smooth muscle and secretory cells.
    *   Activated when a hormone or neurotransmitter binds to a G-protein-coupled receptor on the cell surface, activating phospholipase C (PLC) to generate IP3. IP3 diffuses through the cytosol to open these channels and release stored calcium.

### Intracellular Calcium-Binding Proteins
Once mobilized, cytosolic calcium exerts its physiological effects by binding to specific calcium-binding proteins. These proteins translate the calcium signal into an active cellular response or act as buffers to prevent calcium toxicity.

*   **[[Calmodulin]]:** A ubiquitous regulatory protein that can bind up to four Ca²⁺ ions. Once activated as a Ca²⁺-calmodulin complex, it activates multiple calmodulin-dependent kinases. In smooth muscle, it activates [[myosin light chain kinase]] (MLCK) to initiate contraction.
*   **[[Cardiac troponins|Troponin C]]:** Located on the thin actin filaments of skeletal muscle and cardiac muscle. Binding of calcium induces a conformational change that moves [[tropomyosin]] out of the way, allowing actin-myosin cross-bridge cycling.
*   **Calbindin (e.g., Calbindin-D9K and D28K):** Intracellular buffer proteins whose expression is stimulated by [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]] (1,25-dihydroxyvitamin D). They facilitate the safe transport of large amounts of calcium across [[Absorption of Carbohydrates\|enterocytes]] during intestinal absorption without causing intracellular toxicity.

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
