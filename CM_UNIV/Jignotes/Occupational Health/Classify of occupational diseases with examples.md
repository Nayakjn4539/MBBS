---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 522
---

# Classify of occupational diseases with examples

### Classification of Occupational Diseases

> [!warning] Diagram Alert
> Flowchart showing the classification of occupational diseases into the six main categories: Physical, Chemical, Biological, Cancers, Dermatitis, and Psychological

**Mnemonic to remember the 6 major categories:**
*<u>**P**</u>enguins <u>**C**</u>an <u>**B**</u>ite <u>**C**</u>razy <u>**D**</u>ogs <u>**P**</u>hysically!*
(<u>**P**</u>hysical, <u>**C**</u>hemical, <u>**B**</u>iological, <u>**C**</u>ancer, <u>**D**</u>ermatitis, <u>**P**</u>sychological)

#### 1. Diseases due to Physical Agents
Workers are frequently exposed to physical factors in the occupational environment that can cause acute or chronic health issues.
*   **Heat:** Heat stroke, heat hyperpyrexia, heat exhaustion, heat syncope, heat cramps, burns, and prickly heat.
*   **Cold:** Trench foot, frostbite, chilblains.
*   **Light:** Occupational cataract, miner’s nystagmus.
*   **Pressure:** Caisson disease (decompression sickness), air embolism, blast injuries.
*   **Noise:** Occupational deafness.
*   **Radiation:** Cancer, leukemia, aplastic anemia, pancytopenia.
*   **Mechanical Factors:** Injuries, accidents.
*   **Electricity:** Burns.

#### 2. Diseases due to Chemical Agents
Chemical hazards act through local action, inhalation, and ingestion. They form a massive part of occupational health hazards.
*   **Gases:** Poisoning due to CO2, CO, H2S, NH3, N2, SO2, etc..
*   **Metals and their compounds:** Toxic hazards from lead (plumbism), mercury, cadmium, manganese, chromium, etc.. 
*   **Chemicals & Solvents:** Acids, alkalies, pesticides, carbon disulfide, benzene, chloroform, trichloroethylene.
*   **Dusts (Pneumoconiosis):** Chronic lung diseases caused by the inhalation of particulate matter (usually 0.5 to 3 microns in size). 

**Important Pneumoconioses:**

| Type of Dust | Disease Name | Causative Agent / Industry |
| :--- | :--- | :--- |
| **Inorganic** | Anthracosis | Coal dust |
| | Silicosis | Silica / Quartz |
| | Asbestosis | Asbestos |
| | Siderosis | Iron |
| **Organic** | Byssinosis | Cotton dust |
| | Bagassosis | Cane dust (Sugarcane) |
| | Tobaccosis | Tobacco dust |
| | Farmer's lung | Hay or grain dust |

#### 3. Diseases due to Biological Agents
These hazards are primarily seen in agricultural workers, veterinarians, abattoir workers, and healthcare staff who are in close contact with animals, soil, or human patients.
*   **Bacterial:** Brucellosis, leptospirosis, anthrax, actinomycosis, tetanus.
*   **Viral/Others:** Encephalitis, hydatidosis, psittacosis, fungal infections.

#### 4. Occupational Cancers
These tumors appear after prolonged exposure, and the disease may develop even long after the cessation of exposure.
*   **Skin cancer:** Exposure to coal tar, X-rays, certain oils, and dyes (e.g., chimney sweeps, gas workers).
*   **Lung cancer:** Exposure to asbestos, nickel, chromium, arsenic, radioactive substances, and gas industry byproducts.
*   **Bladder cancer:** Exposure to aromatic amines (aniline dyes, beta-naphthylamines, benzidine) often seen in dye, rubber, and electric cable industries.
*   **Leukemia:** Exposure to benzol, X-rays, and radioactive substances.

#### 5. Occupational Dermatitis
The skin is commonly affected by direct contact with industrial agents.
*   **Causes:** Physical risks (heat, cold, friction, radiation), chemical risks (acids, alkalies, dyes, solvents, tar, pitch), and biological agents.
*   **Manifestations:** Contact dermatitis (from primary irritants) and allergic eczema (from sensitizing substances).

#### 6. Diseases of Psychological Origin
These conditions arise from the worker's failure to adapt to their psychosocial environment.
*   **Examples:** Industrial neurosis, hypertension, peptic ulcer.
*   **Precipitating Factors:** Emotional stress, poor human relationships, frustration, insecurity, lack of job satisfaction, and poor leadership.

---
**Clinical Relevance:**
Always take a meticulous *occupational history* when a patient presents with chronic respiratory symptoms, unexplained dermatological lesions, or vague neurobehavioral changes. Many occupational diseases, particularly occupational cancers and pneumoconioses, have a long latent period (often 10 to 25 years). Failing to ask a patient about their previous employment history (e.g., working in a coal mine or rubber factory 20 years ago) might cause you to misdiagnose a critical occupational condition.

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
