---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 537
---


# Viral Pneumonias (Primary Atypical Pneumonia)

## Definition
Viral pneumonia, also referred to as primary atypical pneumonia or interstitial pneumonitis, is a respiratory infection characterized by patchy or diffuse inflammation primarily confined to the alveolar septa and pulmonary interstitium, lacking the dense alveolar exudate typically seen in bacterial pneumonias. 

## Etiology 
A variety of respiratory and systemic viruses can cause pneumonia. The specific causative agent often correlates with the patient's age and immune status. 

*Mnemonic for common viral agents:* **C**hildren **R**eally **A**lways **I**nhale **M**any **V**iruses
*   **C** - [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV): Common in immunocompromised patients, such as post-transplant or AIDS patients.
*   **R** - [[Respiratory syncytial virus]] (RSV): The most common cause in infants and young children.
*   **A** - [[Adenovirus]]: Common in military recruits and closed populations.
*   **I** - [[Influenza virus]] (Types A and B): Affects all ages, but poses severe risks to the elderly and immunocompromised.
*   **M** - [[Measles virus]] (Rubeola): Seen in unvaccinated children or as a complication of measles.
*   **V** - [[Varicella-Zoster virus]] (VZV): Seen in adults or immunocompromised individuals.

*(Note: While bacteria like [[Mycoplasma pneumoniae]] and Chlamydia pneumoniae also cause "atypical pneumonia", the morphological tissue response closely mirrors that of true viral pneumonias).*

## Pathogenesis
The virus is inhaled and selectively attaches to the respiratory epithelium. 
Viral replication leads to cellular necrosis and sloughing of the affected epithelial cells. 
A localized inflammatory response is mounted, which predominantly involves the pulmonary interstitium and alveolar septa rather than filling the alveolar spaces. 
In severe cases, severe endothelial and epithelial damage leads to leakage of protein-rich fluid into the alveoli, resulting in the formation of hyaline membranes.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of viral pneumonia, showing viral inhalation, attachment to respiratory epithelium, resulting cell necrosis, and progression to interstitial inflammation and hyaline membrane formation

## Morphologic Features

### Gross Pathology
*   The lungs are characteristically heavy, congested, and subcrepitant (having a decreased air content).
*   The involvement varies from patchy consolidation to massive, widespread consolidation of one or both lungs.
*   The cut surface of the lung exudes a small amount of frothy or bloody fluid.
*   Unlike bacterial pneumonias, the pleural reaction (e.g., pleuritis or significant effusion) is usually infrequent and mild.

### Microscopic Pathology (Histopathology)
*   **Hallmark Feature:** Interstitial pneumonitis is the defining microscopic characteristic.
*   **Alveolar Septa:** The septa are widened and oedematous, heavily infiltrated by a mononuclear inflammatory infiltrate comprised mostly of [[lymphocytes]], [[macrophages]], and plasma cells.
*   **Alveolar Spaces:** Generally free of cellular exudate, which differentiates it from typical lobar pneumonia.
*   **Severe Cases:** Alveolar lining cells undergo necrosis and hyperplasia, often leading to the deposition of pink hyaline membranes lining the alveolar walls, a picture resembling [[Acute Respiratory Distress Syndrome]] (ARDS).
*   **Superimposed Infection:** If intra-alveolar [[Leukocyte Classification#Neutrophils|neutrophils]] are prominently present, it usually indicates a superimposed bacterial infection.

### Specific Viral Morphological Clues
Certain viruses leave characteristic footprint cytopathic effects in the lung tissue:

| Virus | Characteristic Histopathological Finding |
| :--- | :--- |
| **Cytomegalovirus** | Markedly enlarged cells containing prominent basophilic intranuclear Owl's eye inclusions and smaller granular intracytoplasmic inclusions. |
| **Measles virus** | Formation of Warthin-Finkeldey giant cells, which are multinucleated giant cells containing glassy eosinophilic intranuclear and intracytoplasmic inclusions. |
| **[[Herpes simplex virus]]** | Presence of Cowdry type A inclusions (eosinophilic intranuclear inclusions surrounded by a clear halo). |
| **Adenovirus** | Enlarged cells with "smudge cells" appearance and typical intranuclear inclusions. |

## Clinical Features
*   **Presentation:** Onset is typically insidious. Patients present with relatively mild upper respiratory symptoms, low-grade fever, headache, myalgias, and a persistent, dry, non-productive cough.
*   **"Atypical" Nature:** Physical examination findings (such as dullness to percussion or crackles) are minimal. The patient's clinical signs are often disproportionately mild compared to the severe radiological findings.
*   **Chest X-ray:** Classically reveals diffuse or patchy interstitial infiltrates (often described as reticulonodular opacities) radiating from the hilum, without clear alveolar consolidation.

## Complications
1.  **Superimposed bacterial pneumonia:** The viral damage to the respiratory epithelium and impairment of the mucociliary escalator predispose the lungs to secondary bacterial infections (commonly caused by *Staphylococcus aureus* or *Streptococcus pneumoniae*).
2.  **Acute Respiratory Distress Syndrome:** Extensive diffuse alveolar damage and abundant hyaline membrane formation can lead to severe hypoxemia and respiratory failure.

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
