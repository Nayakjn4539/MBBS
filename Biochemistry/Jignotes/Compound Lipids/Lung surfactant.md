---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 464
---

### Lung Surfactant

**Lung surfactant** is an extracellular fluid layer lining the pulmonary alveoli that significantly decreases surface tension at the air-liquid interface. By reducing surface tension, it prevents [[atelectasis]] (collapse of the lung alveoli) at the end of the expiration phase and greatly reduces the work of breathing. 

> [!warning] Diagram Alert
> mechanism of lung surfactant decreasing surface tension and preventing alveolar collapse during expiration

#### Source of Production
*   Lung surfactant is synthesized and secreted by **Type II pneumocytes** (also referred to as epithelial type II cells or granular pneumocytes).
*   The self-assembly of [[phospholipids]] into bilayers and surface films is driven by[[Water#Hydrophobic Interactions|hydrophobic interactions]]].

#### Composition of Lung Surfactant
Lung surfactant is a complex, amphipathic mixture consisting primarily of [[lipids]] (approximately 90%) and [[Protein|proteins]] (approximately 10%).

| Component Category | Specific Molecules | Key Features & Functions |
| :--- | :--- | :--- |
| **Phospholipids** | **Dipalmitoyl phosphatidylcholine** (DPPC) / **[[Dipalmitoyl lecithin]]** (DPL) | The major component (>80% of the extracellular fluid layer). Contains palmitic acid (16:0) residues at both the sn-1 and sn-2 positions. It is the primary agent responsible for lowering surface tension. |
| | **Phosphatidylglycerol** | A non-nitrogenous glycerophosphatide that works synergistically with DPPC to reduce surface tension. |
| | **[[Phosphatidylinositol]]** | A minor phospholipid component in the surfactant mixture. |
| **Neutral Lipids** | **[[Cholesterol]]** | Derived primarily from plasma lipoproteins. Helps regulate the fluidity and stability of the surfactant film. |
| **Proteins** | **Surfactant proteins A, B, and C** | Specialized 18-kDa and 36-kDa proteins that alter the molecular structure of the phospholipid film, stabilizing it and maintaining its flexibility. |

*Mnemonic for Surfactant Composition:* **DPPC**
*   **D** - **D**ipalmitoyl lecithin (Major lipid component)
*   **P** - **P**hosphatidylglycerol
*   **P** - **P**roteins (Surfactant proteins A, B, C)
*   **C** - **C**holesterol

#### Fetal Lung Maturity and the [[Acute Respiratory Distress Syndrome|Lecithin-Sphingomyelin Ratio]]
The production of surfactant components follows a precise timeline during [[Apoptosis|fetal development]], making [[amniotic fluid]] analysis a critical diagnostic tool for assessing lung maturity.
*   **Before 28 weeks:** The fetal lung primarily synthesizes **[[sphingomyelin]]**.
*   **24th to 32nd week:** Type II granular pneumocytes appear in the alveolar epithelium and start producing lamellar bodies (intracellular [[phosphatidylcholine]] storage organelles).
*   **After 32 weeks:** As the fetal lung matures, the synthesis of lecithin (DPPC) sharply increases, while sphingomyelin levels remain relatively constant.
*   **Lecithin-sphingomyelin ratio (L/S ratio):** An index of fetal lung maturity measured via amniocentesis.
    *   **L/S ratio < 2.0:** Indicates immature lungs and a high risk of developing respiratory distress.
    *   **L/S ratio ≥ 2.0:** Indicates full lung maturity (typically achieved at approximately 34 weeks of gestation).

#### Clinical Significance: [[Respiratory Distress Syndrome]] (RDS)
**Respiratory Distress Syndrome**, also known as Infant Respiratory Distress Syndrome (IRDS), is a major cause of neonatal morbidity and mortality, particularly in premature infants.

*   **Pathophysiology:** Immature lungs fail to synthesize adequate amounts of dipalmitoyl lecithin (the main pulmonary surfactant). This deficiency drastically increases surface tension, leading to collapsed alveoli, difficulty with air exchange, and hypoxia.
*   **Risk Factors:** The incidence of RDS varies directly with the degree of prematurity.
*   **Prevention (Antenatal):** Administration of **[[Topical and Systemic Corticosteroids|corticosteroids]]** (e.g., [[dexamethasone]]) to the mother prior to premature delivery accelerates the maturation of the fetal lung and stimulates surfactant production.
*   **Treatment (Postnatal):** 
    *   Administration of exogenous human or artificial **lung surfactant** directly via intratracheal instillation reduces surface tension and improves breathing.
    *   Supportive therapy with oxygen and mechanical ventilation.

*Note on Adult RDS:* Surfactant insufficiency can also occur in adults if Type II pneumocytes are destroyed as an adverse effect of immunosuppressive medications or chemotherapeutic drugs (e.g., [[Bleomycins|bleomycin]]).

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
