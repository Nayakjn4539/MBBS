---
status: pending
tags: []
subject: Biochemistry
topic: Compound Lipids
up: 465
---


# Respiratory Distress Syndrome (RDS)

### Definition and Pathophysiology
Respiratory distress syndrome (RDS), frequently seen as infant respiratory distress syndrome (IRDS), is a major cause of neonatal morbidity and mortality. It primarily affects premature infants due to the immaturity of their lungs.

*   **Core Defect:** The syndrome is caused by a deficiency in [[pulmonary surfactant]].
*   **Normal Function:** Normally, lung surfactants reduce the surface tension at the air-liquid interface of the lung alveoli. This critically lowers the work of breathing and prevents the alveoli from collapsing during expiration.
*   **Pathological State:** Without adequate surfactant, the alveoli collapse at the end of expiration (a condition known as atelectasis), leading to severely impaired gas exchange and respiratory failure.

### Composition of Lung Surfactant
Lung surfactant is a complex mixture of compound lipids and proteins. It is synthesized and secreted via exocytosis by type II epithelial cells (also known as granular pneumocytes) lining the alveolar surfaces. 

The major constituents include:
1.  **Dipalmitoyl phosphatidylcholine (DPPC):** Also widely known as [[dipalmitoyl lecithin]], this is the primary and most active lipid component responsible for lowering surface tension.
2.  **Phosphatidyl glycerol:** Another key phospholipid component.
3.  **[[Cholesterol]]:** Helps regulate the fluidity of the surfactant layer.
4.  **Surfactant proteins:** Specifically, surfactant proteins A, B and C, which are essential for the proper spreading and function of the lipid layer.

> [!warning] Diagram Alert
> a cross-section of a lung alveolus demonstrating type II epithelial cells secreting surfactant into the alveolar space, preventing its collapse

### Fetal Lung Maturity and the L/S Ratio
During fetal development, the lipid composition of the lungs undergoes a significant shift, which is used clinically to assess fetal maturity.

*   **Before 28 weeks of gestation:** The fetal lung primarily synthesizes [[sphingomyelin]], keeping its concentration in the [[amniotic fluid]] higher than or equal to lecithin.
*   **At 31 to 32 weeks of gestation:** The synthesis of lecithin surges sharply.
*   **Clinical Assessment:** The lecithin-sphingomyelin ratio (L/S ratio) in the amniotic fluid is evaluated to determine if the fetal lungs are mature enough to survive outside the uterus. 

| L/S Ratio | Gestational Age Correlation | Clinical Interpretation | Risk of RDS |
| :--- | :--- | :--- | :--- |
| **< 2.0** | Usually < 34 weeks | Immature lungs | High |
| **$\ge$ 2.0** | Usually $\ge$ 34 weeks | Full lung maturity | Low |

> [!warning] Diagram Alert
> line graph plotting the concentrations of lecithin and sphingomyelin in amniotic fluid against gestational age in weeks, showing the sharp rise of lecithin crossing the flat sphingomyelin line at around 31 weeks

### Adult Respiratory Distress Syndrome (ARDS)
While RDS is most commonly associated with premature neonates, a similar condition can occur in adults. 
*   **Etiology:** ARDS occurs when type II epithelial cells are damaged or destroyed.
*   **Causes:** This destruction can be an adverse side effect of immunosuppressive medications or chemotherapeutic drugs, such as [[Bleomycins|bleomycin]].

### Management and Treatment
The clinical management of RDS involves both preventative and responsive measures:

*   **Antenatal Treatment (Prevention):** If premature birth is imminent, [[glucocorticoids]] are administered to the mother. This accelerates fetal lung maturation and stimulates the production of pulmonary surfactant.
*   **Postnatal Treatment:** Administration of natural or artificial surfactant directly into the infant's respiratory tract to reduce alveolar surface tension and ease the work of breathing. 

> **Mnemonic for Surfactant and L/S Ratio:**
> *   **"Lungs Love Lecithin"** – Reminds you that **Lecithin** (DPPC) is the main lipid of lung surfactant.
> *   **"Two is True"** – Reminds you that an L/S ratio of **2** means **True** maturity of the fetal lungs!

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
