---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 518
---

# Chronic Bronchitis

### Definition
Chronic bronchitis is an obstructive pulmonary disease defined clinically as the presence of a persistent productive cough with expectoration on most days for at least 3 consecutive months of the year, for 2 or more consecutive years, in the absence of any other identifiable cause (such as [[Tuberculosis]]). It is a major clinical phenotype of Chronic Obstructive Pulmonary Disease ([[Chronic Bronchitis|COPD]]).

Unlike pulmonary emphysema, which is defined morphologically by the destruction of alveolar walls, chronic bronchitis is defined purely by its clinical symptoms. 

### Etiopathogenesis & Risk Factors
The development of chronic bronchitis is driven by chronic irritation of the respiratory tract, leading to excessive mucus production. 

1. **Cigarette smoking**: This is the most dominant and important cause, present in up to 90% of patients. Smoke acts as a direct irritant that:
   * Impairs ciliary movement and clearance.
   * Causes [[hypertrophy]] and [[hyperplasia]] of the mucus-secreting glands.
   * Stimulates the vagus nerve, leading to bronchoconstriction.
   * Causes significant obstruction in the small airways.
2. **Atmospheric pollution**: High incidence is observed in heavily industrialized, smoke-polluted urban areas due to exposure to sulfur dioxide, nitrogen dioxide, toxic fumes, and particulate dust.
3. **Occupational exposure**: Workers engaged in environments with organic or inorganic dusts (e.g., plastic factories or cotton mills causing byssinosis) have a high risk of developing disabling chronic bronchitis.
4. **Infection**: Bacterial, viral, and mycoplasmal infections usually do not initiate the disease but occur secondary to the underlying bronchial damage. Smoke heavily predisposes the respiratory tract to these infections, which are responsible for acute exacerbations. 
5. **Genetic factors and Passive smoking**: There is a familial predisposition to the disease. Non-smokers living in smoke-filled environments (passive smoking) show increased blood levels of [[carbon monoxide]] and have a higher risk of developing the condition.

### Morphological Features
The pathological hallmark of chronic bronchitis is the overproduction of mucus due to glandular enlargement. 

#### Gross Pathology
* The bronchial wall is distinctly thickened, hyperaemic, and oedematous.
* The lumina of the bronchi and bronchioles frequently contain excessive mucus plugs and purulent exudate.

#### Microscopic Pathology
* **Reid index elevation**: There is a prominent increase in the thickness of the submucosal mucus glands in the large, cartilage-containing airways.
* **Epithelial changes**: The bronchial epithelium frequently exhibits squamous metaplasia and dysplasia as an adaptive response to chronic irritation.
* **Small airway changes**: The smaller non-cartilaginous airways exhibit marked goblet cell hyperplasia, along with intraluminal and peribronchial fibrosis. 
* **Inflammation**: Surprisingly, there is usually only a mild chronic inflammatory cell infiltrate in the bronchial walls.

> [!warning] Diagram Alert
> A histological cross-section of a normal bronchus compared to a chronic bronchitic airway, highlighting the thickened submucosal gland layer, goblet cell hyperplasia, and the measurement markers for the Reid Index

### The Reid Index
The Reid index is a histological measurement used to quantitatively assess the severity of submucosal gland hyperplasia in the major airways.

| **Parameter** | **Description** |
| :--- | :--- |
| **Formula** | Ratio of the thickness of the submucosal gland layer to the total thickness of the bronchial wall (measured from the basement membrane of the epithelium to the inner perichondrium of the cartilage). |
| **Normal Value** | Approximately 0.4. |
| **In Chronic Bronchitis** | Markedly increased (> 0.4) due to hyperplasia and hypertrophy of the mucus glands. |

### Clinical Features
Patients with predominant chronic bronchitis typically present around the age of 50 years, which is often a decade earlier than patients presenting with predominant pulmonary emphysema. 

* **Blue bloaters**: Patients are classically referred to as "Blue bloaters" because they frequently exhibit [[Cyanosis in newborn|cyanosis]] (blue) and tend to be obese or suffer from fluid retention (bloater).
* **Productive cough**: Occurs early in the disease course, associated with copious amounts of mucoid sputum (or purulent sputum during infective exacerbations).
* **Recurrent infections**: Highly frequent recurrent respiratory infections.
* **Complications**: Progressive [[hypoxia]] leads to pulmonary hypertension, ultimately resulting in cor pulmonale (right heart failure) and hypercapneic respiratory failure, which are the usual terminal events.

> **Mnemonic:** Features of a **BLUE** bloater (Chronic Bronchitis):
> **B** - **Bronchial obstruction** (due to mucus)
> **L** - **Lots of sputum** (persistent productive cough)
> **U** - **Unoxygenated** (resulting in profound cyanosis)
> **E** - **[[Edema]]** (secondary to cor pulmonale / right heart failure)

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
