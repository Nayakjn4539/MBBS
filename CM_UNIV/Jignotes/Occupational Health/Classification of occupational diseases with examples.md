---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 517
---

# Classification of occupational diseases with examples

# Classification of Occupational Diseases

> [!warning] Diagram Alert
> A flowchart showing the broad classification of occupational diseases into Physical, Chemical, Biological, Cancers, Dermatosis, and Psychological origins with one key example each

Occupational diseases are defined as diseases arising out of or in the course of employment. They are broadly classified into six main categories based on the causative agents and the systems involved.

### **<u>P</u>**enguins **<u>C</u>**an **<u>B</u>**ite **<u>C</u>**razy **<u>D</u>**ancing **<u>P</u>**igs!
A funny mnemonic to remember the six main classes of occupational diseases:
*   **P**enguins = **P**hysical agents
*   **C**an = **C**hemical agents
*   **B**ite = **B**iological agents
*   **C**razy = **C**ancers (Occupational)
*   **D**ancing = **D**ermatosis (Occupational)
*   **P**igs = **P**sychological origin

---

### 1. Diseases due to Physical Agents
These diseases result from harmful physical factors present in the working environment.
*   **Heat:** Heat hyperpyrexia, heat exhaustion, heat syncope, heat cramps, burns, and localized effects like prickly heat. 
*   **Cold:** Trench foot, frostbite, and chilblains.
*   **Light:** Occupational cataract and miner's nystagmus (due to poor illumination).
*   **Pressure:** Caisson disease (decompression sickness), air embolism, and blast injuries (explosions).
*   **Noise:** Occupational deafness.
*   **Radiation:** Cancer, leukemia, aplastic anemia, and pancytopenia.
*   **Vibration:** "White fingers" (spasm of the fine blood vessels of the fingers).
*   **Mechanical & Electricity:** Injuries, accidents, and electrical burns.

### 2. Diseases due to Chemical Agents
Chemical hazards are on the rise due to the introduction of complex chemicals in modern industries, acting through inhalation, ingestion, or local contact.
*   **Gases:** Exposure to CO2, CO, HCN, CS2, NH3, N2, H2S, HCl, and SO2 leading to gas poisoning.
*   **Metals and their compounds:** Toxic hazards from lead (plumbism), mercury, cadmium, manganese, beryllium, arsenic, and chromium.
*   **Chemicals & Solvents:** Acids, alkalis, pesticides, carbon bisulphide, benzene, trichloroethylene, and chloroform.
*   **Dusts (Pneumoconioses):** Caused by the inhalation of fine dust particles (0.5 to 3 microns) which settle in the alveoli.

| Type of Dust | Dust Source | Occupational Disease |
| :--- | :--- | :--- |
| **Inorganic Dusts** | Coal dust | Anthracosis |
| | Silica | Silicosis |
| | Asbestos | Asbestosis, lung cancer |
| | Iron | Siderosis |
| **Organic (Vegetable) Dusts** | Cotton dust | Byssinosis |
| | Cane fiber / Sugarcane dust | Bagassosis |
| | Tobacco | Tobaccosis |
| | Hay or grain dust | Farmer’s lung |

### 3. Diseases due to Biological Agents
Workers exposed to infected animals, their products, or contaminated soil and water can contract various zoonotic and parasitic infections.
*   *Examples:* Brucellosis, leptospirosis, anthrax, actinomycosis, hydatidosis, psittacosis, tetanus, encephalitis, and fungal infections.

### 4. Occupational Cancers
Prolonged exposure to specific industrial carcinogens can lead to malignancies, sometimes appearing 10 to 25 years after exposure.
*   **Skin Cancer:** Caused by coal tar, X-rays, certain oils, and dyes.
*   **Lung Cancer:** Hazard in gas, asbestos, nickel, and chromium industries.
*   **Bladder Cancer:** Associated with aromatic amines (like beta-naphthylamines, benzidine) in the dye, rubber, and electric cable industries.
*   **Leukemia:** Due to exposure to benzol, roentgen rays, and radioactive substances.

### 5. Occupational Dermatosis
Skin conditions form a massive bulk of occupational illnesses.
*   *Examples:* Dermatitis and eczema. These can be caused by *primary irritants* (acids, alkalis, dyes) or *sensitizing substances* that cause allergic dermatitis.

### 6. Diseases of Psychological Origin
Arise from a worker's failure to adapt to an alien psychosocial environment, frustration, or poor human relationships at work.
*   *Examples:* Industrial neurosis, hypertension, and peptic ulcer.

---

**Clinical Relevance:** 
When evaluating a patient with chronic respiratory distress, always take a detailed occupational history. For example, a patient presenting with an *"egg-shell calcification"* or a *"snow-storm"* appearance on a chest X-ray should immediately raise the clinical suspicion of **Silicosis**, a dangerous inorganic pneumoconiosis frequently complicated by Pulmonary Tuberculosis (Silico-tuberculosis). Recognizing the occupational link is the only way to halt exposure and initiate *Disability Limitation*.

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
