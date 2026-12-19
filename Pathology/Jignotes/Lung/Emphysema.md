---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 517
---

# Emphysema

### Definition
Emphysema is defined morphologically as an abnormal, permanent enlargement of the air spaces distal to the terminal bronchiole (which includes the respiratory bronchiole, alveolar duct, and alveolus), accompanied by the destruction of their walls without significant fibrosis. Dilatation of air spaces without tissue destruction is specifically termed overinflation.

### Pathogenesis
The core mechanism behind alveolar wall destruction is the protease-antiprotease mechanism. Normally, there is a strict balance between lung-destroying proteases (like elastase) and lung-protecting antiproteases. In emphysema, this balance is severely disrupted:

*   **[[Alpha 1 antitrypsin|Alpha-1 antitrypsin deficiency]]:** Alpha 1 antitrypsin (a-1 AT) is a major serine protease inhibitor synthesized in the liver. The normal genetic phenotype is PiMM. The deficient phenotype is PiZZ, and about 80% of PiZZ patients eventually develop emphysema. A Pi null phenotype presents with completely undetectable levels of a-1 AT.
*   **Role of [[Leukocyte Classification#Neutrophils|Neutrophils]]:** These inflammatory cells are a major source of elastase, cellular proteases (such as proteinase 3 and cathepsin), matrix metalloproteinases, and oxygen-derived free radicals.
*   **Role of Smoking:** Cigarette smoke dramatically recruits inflammatory cells into the lung, stimulates the release of elastase, and generates oxygen-derived free radicals. These free radicals oxidatively injure and inactivate the native antiproteases, leaving the lung vulnerable to enzymatic destruction. 

> [!warning] Diagram Alert
> flowchart showing the protease-antiprotease mechanism in the pathogenesis of emphysema

### Classification of Emphysema
Emphysema is classified anatomically according to the portion of the acinus it involves.

**1. Centriacinar emphysema (Centrilobular)**
*   Affects the central or proximal part of the acini (the respiratory bronchioles), while the distal alveoli are spared.
*   It typically affects the upper lobes of the lung.
*   It is the most common type and is strongly associated with smoking. It frequently coexists with [[chronic bronchitis]].

**2. Panacinar emphysema (Panlobular)**
*   Characterized by uniform dilatation of the entire acinus, extending from the respiratory bronchiole to the terminal blind alveoli.
*   It usually affects the lower lobes of the lung.
*   It is characteristically associated with alpha-1-antitrypsin deficiency.

**3. Paraseptal emphysema (Distal acinar)**
*   The proximal portion of the acinus is normal, while the distal acini are noticeably enlarged.
*   It typically occurs adjacent to the pleura and connective tissue septae.
*   It is heavily associated with instances of spontaneous pneumothorax in young adults.

**4. Irregular emphysema (Para-cicatricial)**
*   Shows irregular involvement of the acinus, constantly associated with lung scarring.
*   While it is considered the most common clinical type, it is usually asymptomatic.

> **Mnemonic for the main types:**
> *   **C**entriacinar = **C**igarettes = **C**rown (Upper lobes)
> *   **P**anacinar = **P**rotease inhibitor deficiency (A1AT) = **P**edestal (Lower lobes)

> [!warning] Diagram Alert
> visual representation of the four major types of emphysema and their specific location within the acinus

### Morphology
**Gross Features**
*   The lungs become excessively voluminous, pale, and exhibit rounded edges.
*   Advanced cases present with bullae (air-filled cyst-like structures larger than 1 cm in diameter) and subpleural blebs. 

**Microscopic Features**
*   Characterized by massive dilatation of air spaces alongside destruction of the septal walls.
*   This forms broken alveoli that appear as characteristic "floating septae" under the microscope.

### Clinical Features
Patients suffering from predominant emphysema are classically referred to as "Pink puffers" because they are able to remain well-oxygenated but suffer from severe tachypnoea.
*   Patients typically present with a long history of slowly increasing, severe exertional dyspnoea.
*   Coughing is a late manifestation and yields only scanty, mucoid sputum.
*   The chest physically deforms into a barrel-shaped appearance and is hyperresonant to percussion.
*   Significant weight loss is commonly observed.
*   Chest X-rays demonstrate a small heart paired with distinctly hyperinflated lungs.
*   Cor pulmonale and hypercapneic respiratory failure are surprisingly rare and generally occur only as terminal events.

### Emphysema vs. Chronic Bronchitis
Because emphysema and chronic bronchitis often coexist, distinguishing their classic clinical features is critical for diagnosis.

| Feature | Emphysema (Predominant) | Chronic Bronchitis (Predominant) |
| :--- | :--- | :--- |
| **Classic Label** | Pink puffer | Blue bloater |
| **Age of Onset** | 50–75 years | 40–45 years |
| **Dyspnoea** | Severe and occurs early | Mild and occurs late |
| **Cough & Sputum** | Late onset with scanty sputum | Early onset with copious sputum |
| **Recurrent Infections**| Occasional | Common |
| **Cor pulmonale** | Rare and terminal | Common |
| **Airway Resistance** | Normal or slightly increased | Markedly increased |
| **Chest X-Ray** | Small heart, hyperinflated lungs | Large heart |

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
