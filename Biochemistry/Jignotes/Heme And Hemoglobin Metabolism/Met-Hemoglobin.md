---
status: pending
tags: []
subject: Biochemistry
topic: Heme And Hemoglobin Metabolism
up: 596
---

# Met-Hemoglobin

### Definition and Properties

Met-hemoglobin (Met-Hb) is an abnormal derivative of [[hemoglobin]] in which the normal ferrous iron (Fe2+) within the heme prosthetic group has been oxidized to the ferric state (Fe3+). 

*   **Color:** It imparts a dark brown color to the blood.
*   **Oxygen Affinity:** Because the iron is in the ferric state, Met-hemoglobin is unable to bind and transport oxygen. 

### Physiological Reconversion Mechanisms
Normally, Met-hemoglobin constitutes less than 1% of the total circulating hemoglobin (approximately 0.3 g/100 mL or about 1.7%). Small quantities of Met-hemoglobin continuously formed in the [[Red Cells|erythrocytes]] due to oxidative stress are rapidly reduced back to the functional ferrous state via multiple enzyme systems:

1.  **NADH-cytochrome b5 reductase (NADH-methemoglobin reductase):** The primary defense system, responsible for approximately 75% of the reducing activity. It requires [[NADH]] generated during [[glycolysis]].
2.  **NADPH-dependent methemoglobin reductase (Diaphorase I):** Accounts for approximately 20% of the reducing activity. It relies on [[NADPH]] generated via the [[hexose monophosphate shunt]].
3.  **Non-enzymatic Antioxidants:** Reduced glutathione (GSH) and [[Vitamin C|ascorbic acid]] (Vitamin C) account for the remaining 5% of the reducing activity.

> [!warning] Diagram Alert
> Flowchart illustrating the oxidation of hemoglobin (Fe2+) to methemoglobin (Fe3+) by reactive oxygen species/drugs, and its reconversion back to normal hemoglobin by NADH-cytochrome b5 reductase and reduced glutathione.

### Methemoglobinemia
[[Methemoglobinemia|Methemoglobinemia]] is a clinical condition characterized by an abnormal accumulation of Met-hemoglobin in the blood, leading to a markedly decreased capacity for oxygen binding and transport. The hallmark sign is **"chocolate cyanosis"**, which refers to the dark bluish coloration of the skin and mucous membranes accompanied by brown-colored blood.

#### Causes of Methemoglobinemia
The etiology can be broadly classified into congenital (inherited) and acquired (toxic) causes:

**1. Congenital Methemoglobinemia**
*   **Cytochrome b5 reductase deficiency:** An inherited enzymatic defect that manifests as [[Cyanosis in newborn|cyanosis]] from birth.
*   **Hemoglobin M (HbM) Variants:** Rare genetic mutations in the alpha-globin chain or beta-globin chain where the proximal or distal histidine residues are typically replaced by tyrosine. These mutations stabilize the ferric state, making the hemoglobin resistant to the reductase enzyme. Examples include:
    *   *HbM Boston* (alpha 58 His -> Tyr)
    *   *HbM Iwate* (alpha 87 His -> Tyr)
    *   *HbM Hyde Park* (beta 92 His -> Tyr)
    *   *HbM Saskatoon* (beta 92 His -> Tyr)
    *   *HbM Milwaukee-1* (beta 67 Val -> Glu)

**2. Acquired (Toxic) Methemoglobinemia**
It is caused by the ingestion or absorption of strong oxidant drugs and chemicals. 
*   *Note:* Patients with [[glucose-6-phosphate dehydrogenase deficiency]] (G6PD deficiency) are particularly vulnerable to drug-induced methemoglobinemia because they lack adequate NADPH required by the erythrocyte antioxidant defense systems.

> **Mnemonic for Acquired Causes of Methemoglobinemia:**
> Remember the acronym **SNAP**!
> *   **S**ulfonamides / Sulfonal
> *   **N**itrates / Nitrites / Nitrobenzene / Nitroprusside
> *   **A**cetaminophen / Aniline dyes / Antipyrin
> *   **P**henacetin

#### Clinical Features by Concentration
The severity of symptoms directly correlates with the percentage of Met-hemoglobin in the blood:

| **Met-Hb Concentration (%)** | **Clinical Presentation / Symptoms** |
| :--- | :--- |
| **10 - 20%** | Mild cyanosis. |
| **20 - 40%** | Visible cyanosis, marked fatigue, and dyspnea with physical activity. |
| **40 - 60%** | Severe cyanosis, prominent cardiopulmonary symptoms, [[tachycardia]], tachypnea, and CNS depression. |
| **> 60%** | Severe ataxia, extreme dyspnea, loss of consciousness, [[coma]], and potentially death. |

### Treatment and Management
Treatment aims to accelerate the reduction of the oxidized ferric iron (Fe3+) back to the functional ferrous state (Fe2+).
*   **Methylene Blue:** The definitive treatment of choice. Administered intravenously (e.g., leukomethylene blue 2 mg/kg), it activates the NADPH-dependent methemoglobin reductase system to rapidly reduce the Met-hemoglobin.
*   **Ascorbic Acid (Vitamin C):** Oral administration (200-500 mg/day) acts as an exogenous reducing agent to help lower Met-Hb levels to 5-10% and reverse cyanosis.
*   **Intravenous Glucose:** May be co-administered to support the required metabolic pathways generating NADH and NADPH.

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
