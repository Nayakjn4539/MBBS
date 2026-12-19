---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 532
---

# Pulmonary Embolism   (Concept chapter Lung)


### Definition
Pulmonary embolism (PE) is defined as an [[embolism]] in which a detached intravascular solid, liquid, or gaseous mass (an embolus) is carried by the bloodstream and occludes the pulmonary arterial tree. 

### Etiology and Risk Factors
In more than 95% of cases, a pulmonary embolus originates from a [[deep vein thrombosis]] (DVT) in the lower extremities. The risk factors for pulmonary embolism are identical to those predisposing an individual to DVT. 

**Mnemonic for Risk Factors: THROMBOSIS**
*   **T**rauma
*   **H**eart failure ([[congestive cardiac failure]])
*   **R**est (prolonged immobility/bed rest)
*   **O**besity / **O**ld age
*   **M**alignancy
*   **B**irth control pills (oral contraceptive use)
*   **O**bstetrics (Pregnancy)
*   **S**urgery
*   **I**nfarction ([[Myocardial Infarction)|myocardial infarction]])
*   **S**troke

> [!warning] Diagram Alert
> Pathogenesis and route of a Deep Vein Thrombus travelling from the lower extremity veins through the right heart to lodge in the Pulmonary Artery

### Pathogenesis and Types of Emboli
The thromboembolus detaches from the systemic venous circulation, travels through the right atrium and right ventricle, and is pumped into the [[pulmonary circulation]] where it lodges in vessels too small to permit further passage. 

*   **Saddle Embolus**: A large, massive embolus that impacts exactly at the bifurcation of the main pulmonary artery, simultaneously blocking both the left and right pulmonary arteries. This frequently causes [[sudden cardiac death]] due to electromechanical dissociation.
*   **Paradoxical Embolus**: Rarely, a venous embolus can bypass the [[Anantomical development of lungs|lungs]] by travelling through a right-to-left shunt (such as a [[patent foramen ovale]] or an atrial septal defect) and enter the systemic arterial circulation.

### Morphology of Pulmonary Infarction
Because the lung has a **dual circulation** (supplied by both the pulmonary arteries and the bronchial arteries), most small emboli do not cause infarction unless there is underlying compromised cardiovascular function. When infarction does occur, it has distinct pathological features:

#### Gross Pathology
*   **Appearance:** Pulmonary infarcts are classically **wedge-shaped**, with their base resting on the pleura and the apex pointing toward the hilum.
*   **Location:** They occur most often in the lower lobes of the lung.
*   **Color:** They are **red infarcts** (hemorrhagic infarcts) due to the spongy nature of the lung tissue and the influx of blood from the unobstructed, parallel [[bronchial circulation]] into the necrotic zone. The cut surface is typically dark purple.
*   **Pleural Surface:** The overlying pleura is usually covered by an exudate, characteristic of fibrinous pleuritis.
*   **Healed Stage:** Old, organized pulmonary infarcts eventually retract and form fibrous, gray-white scars.

> [!warning] Diagram Alert
> Gross morphology of a wedge-shaped red pulmonary infarct at the lung periphery, with its base on the pleural surface

#### Microscopic Pathology
*   The hallmark histological feature is coagulative necrosis of the alveolar walls.
*   Early stages exhibit intense alveolar capillary congestion and infiltration by [[Leukocyte Classification#Neutrophils|neutrophils]].
*   The ghost outlines of the [[alveoli]] are often filled with blood.
*   In later stages, the area is invaded by hemosiderin-laden macrophages (phagocytes), followed by the formation of granulation tissue and eventual fibrosis.
*   Lines of Zahn (alternating layers of platelets/fibrin and red blood cells) may be observed within the occluding thromboembolus, differentiating an antemortem thrombus from a postmortem clot.

### Clinical Features
Depending on the size and location of the embolus, clinical presentations vary widely. 
*   Many small emboli are completely asymptomatic.
*   Symptomatic patients classically present with [[Common Respiratory symptoms#Dyspnea|dyspnea]] (shortness of breath), pleuritic chest pain, palpitations, [[Common Respiratory symptoms#Hemoptysis|hemoptysis]] (coughing up blood), and [[syncope]]. 
*   Massive occlusion can lead to acute [[right-sided heart failure]] (acute cor pulmonale), shock, or [[sudden death]].

### Complications and Fate of the Embolus
1.  **Resolution or Organization (Most Common):** The vast majority (60-80%) of small pulmonary emboli are clinically silent and are completely resolved by the body's natural fibrinolytic activity without causing infarction, thanks to the adequate perfusion provided by the bronchial circulation.
2.  **Massive Pulmonary Embolism:** Obstruction of 60% or more of the pulmonary circulation can rapidly induce cardiovascular collapse, massive cor pulmonale, and sudden death.
3.  **[[Pulmonary Hypertension]]:** Chronic, recurrent small emboli that fail to resolve and instead become reorganized and incorporated into the vessel wall over time can lead to chronic pulmonary hypertension, pulmonary arteriosclerosis, and chronic cor pulmonale.

### Laboratory Diagnosis
*   **D-dimer assay:** A cross-linked fibrin degradation product. Assays like the latex agglutination test or [[Enzyme-Linked Immunosorbent Assay|ELISA]] are highly sensitive for detecting small amounts of D-dimer. A negative test is commonly used to effectively exclude the diagnosis of DVT and PE.
*   **Electrocardiography (ECG):** Important to evaluate right heart strain and rule out conditions like acute myocardial infarction.
*   Imaging (e.g., CT pulmonary angiography) is typically required for definitive anatomical confirmation.

### Differentiating Pulmonary Thrombosis vs. Pulmonary Thromboembolism
| Feature | Pulmonary Thrombosis | Pulmonary Thromboembolism |
| :--- | :--- | :--- |
| **Pathogenesis** | Formed locally in the lung vasculature | Travelled from a distant site (mostly leg DVT) |
| **Location** | Typically in smaller pulmonary arteries and branches | Often impacts major pulmonary arteries and large branches |
| **Attachment** | Firmly adherent to the vessel wall | Loosely attached or lying free within the lumen |
| **Microscopy** | Prominent Lines of Zahn | Mixed with blood clot, Lines of Zahn are less distinct or rare |
*(Adapted from morphological and pathogenetic distinctions)*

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
