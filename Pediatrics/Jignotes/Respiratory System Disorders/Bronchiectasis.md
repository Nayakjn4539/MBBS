---
status: pending
tags: []
subject: Pediatrics
topic: Respiratory System Disorders
up: 327
---

# Bronchiectasis

**Definition**
Bronchiectasis is a chronic suppurative lung disease characterized by the destruction of the bronchial and peribronchial tissues, the abnormal and irregular dilatation of the bronchi, and the accumulation of infected material in the dependent airways. 

**Pathophysiology**
The structural damage to the bronchial wall causes segmental areas of lung collapse, which subsequently exert a negative pressure on the damaged bronchi, forcing them to dilate. The bronchial dilation is widespread and patchy, and the affected airways may exhibit cylindrical, fusiform, or saccular dilatation. Because the pulmonary secretions cannot drain properly, the dilated airways become highly prone to recurrent bacterial infection. This creates a vicious cycle of persistent infection, ongoing inflammation, and further scarring, which ultimately results in severe airway obstruction.

**Etiology**
The causes of bronchiectasis can be broadly classified into congenital/genetic conditions and acquired factors.

*Congenital and Genetic Causes*
*   **[[Cystic fibrosis]] (CF):** A major genetic cause; it should be suspected in patients presenting with recurrent lower respiratory infections, malabsorption, and a history of meconium ileus in the neonatal period.
*   **Primary ciliary dyskinesia (PCD):** An autosomal recessive disorder where cilia beat abnormally and are structurally defective, impairing mucociliary clearance. **Kartagener syndrome** is a specific presentation of PCD characterized by the clinical triad of bronchiectasis, situs inversus, and sinusitis.
*   **Immunodeficiency syndromes:** Conditions that compromise the immune system can lead to recurrent pulmonary infections and subsequent bronchiectasis.
*   **Young syndrome:** A rare condition presenting with sinusitis, bronchiectasis, and azoospermia (which is typically detected later in life).
*   **Congenital Structural Anomalies:** Such as bronchomalacia, communicating bronchial cysts, or a sequestrated lung.

*Acquired Causes*
*   **Post-Infectious:** Most acquired cases follow severe or recurrent respiratory infections in infancy and early childhood, such as [[pneumonia]], [[measles]], [[bronchiolitis]], bronchitis, or whooping cough (pertussis).
*   **Aspiration:** Secondary to recurrent aspiration of gastric contents or food into the respiratory tract.
*   **[[Foreign body aspiration, Tracheostomy and Hoarseness#Foreign Body Aspiration|Foreign body aspiration]]:** Forgotten or retained foreign bodies in the airways lead to recurrent localized infections, resulting in localized bronchiectasis.

> **Mnemonic for Etiology of Bronchiectasis:** **C**hronic **I**nfections **F**orce **B**ronchial **D**ilatation
> *   **C**ystic fibrosis / Ciliary dyskinesia
> *   **I**mmunodeficiency
> *   **F**oreign body aspiration
> *   **B**ronchial anomalies (congenital)
> *   **D**iseases of childhood (Measles, Pertussis, Pneumonia)

**Clinical Features**
The clinical presentation depends on the extent and duration of the underlying illness.
*   **Chronic Cough:** The most prominent symptom is a chronic, prominent morning cough associated with copious mucopurulent expectoration (sputum production).
*   **[[Common Respiratory symptoms#Hemoptysis|Hemoptysis]]:** As the illness progresses, the sputum may become blood-streaked, or frank hemoptysis may occur.
*   **Respiratory Distress:** Recurrent exacerbations cause breathlessness and significant morbidity due to the progressive loss of lung function and obstructive lung disease.
*   **Systemic Symptoms:** Poor general health, anorexia (loss of appetite), irritability, and poor weight gain or [[failure to thrive]].
*   **Physical Signs:** Severe or chronic cases often manifest with finger clubbing and chest deformity.

**Investigations and Diagnosis**
Every child with bronchiectasis must undergo a thorough investigation to identify the underlying cause and assess the extent of lung damage.

| Investigation | Findings / Purpose |
| :--- | :--- |
| **High-resolution computed tomography (HRCT)** | The gold standard imaging modality for confirming the presence, type, and extent of bronchiectasis. |
| **Chest X-ray** | May show honeycombing (multiple small abscess cavities) in the involved area, tram tracks radiating from the hilum, and peribronchial thickening. |
| **Sputum Culture and Sensitivity** | Identifies colonizing bacteria to guide the appropriate choice of antibiotics during acute exacerbations. |
| **Sweat Chloride Test** | Quantitative pilocarpine iontophoresis is essential to rule out cystic fibrosis in suspected cases. |
| **Tuberculin test (Mantoux)** | Performed to exclude underlying pulmonary tuberculosis. |
| **[[Bronchoscopy]]** | Indicated if surgical intervention is being considered, or to rule out and remove a retained foreign body. |

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for a child presenting with chronic productive cough and clubbing leading through chest x-ray hrct and specific etiologic tests like sweat chloride and immune workup

**Management**
The management is multidisciplinary, focusing on preventing further lung damage, maintaining airway clearance, and treating exacerbations.

*Medical Management*
*   **Chest Physiotherapy:** A mainstay of treatment, essential for maintaining airway clearance. Techniques include chest clapping, vibrations, and postural drainage to facilitate the removal of copious bronchial secretions. Assistance by a trained pulmonary physiotherapist is highly beneficial.
*   **Antibiotic therapy:** Prompt and aggressive treatment of bacterial exacerbations with antibiotics, strictly tailored to sputum culture sensitivities.
*   **Long-Term Outlook:** Children with generalized disease may show clinical improvement with optimized medical treatment alone by the time they reach adolescence.

*Surgical Management*
*   **Surgical resection:** Indicated for children with highly localized disease and severe, uncontrollable symptoms, or when there is extrinsic compression of the bronchi by mediastinal masses.
*   **Post-Operative Caution:** If the child cannot fully cooperate with postural coughing during the post-operative period, segmental or lobar collapse can occur, paving the way for new bronchiectatic lesions to form.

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
