---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 467
---

# Discuss the sources and hazards of indoor air pollution

### **Indoor Air Pollution: Sources and Hazards**

The indoor environment represents a critical microenvironment where people spend a vast majority of their time. With modern improvements in energy efficiency, homes have become relatively airtight, which reduces ventilation and significantly raises the concentration of indoor pollutants. Indoor air pollution is now recognized to contribute more to overall population exposure than outdoor environments.

> [!warning] Diagram Alert
> A flowchart illustrating the transition of indoor air pollutants from their sources (e.g., solid fuel combustion, building materials, tobacco smoke) to human respiratory and systemic health hazards

---

#### **Sources of Indoor Air Pollution**

Indoor air pollution originates from a combination of indoor activities and the ingress of outdoor pollutants. The major global contributors include the combustion of solid fuels (wood, coal, animal dung), tobacco smoking, emissions from furnishings and construction materials, and poorly maintained climate control systems. 

To easily remember the specific pollutants and their indoor sources, use the following mnemonic:

**Mnemonic: C MORON SCARF**

| Letter | Pollutant | Major Indoor Sources |
| :--- | :--- | :--- |
| **C** | **C**arbon monoxide | Fuel/tobacco combustion, stoves, gas heaters |
| **M** | **M**ineral fibres | Household appliances |
| **O** | **O**zone | Electric arcing, UV light |
| **R** | **R**adon & its daughters | Soil under buildings, construction and building materials |
| **O** | **O**rganic vapours & VOCs | Solvents, adhesives, resins, aerosols, consumer products, cooking |
| **N** | **N**itrogen oxides | Gas cookers, cigarettes, fuel combustion |
| **S** | **S**ulphur oxides | Coal combustion |
| **C** | **C**arbon dioxide | Combustion, human respiration |
| **A** | **A**sbestos | Insulation, fire-proofing, remodelling/demolition of construction materials |
| **R** | **R**espirable (Fine) particles | Tobacco smoke, stoves, aerosols, cleaning operations, cooking |
| **F** | **F**ormaldehyde | Particle board, carpet adhesives, insulation, furnishings |

*Additional sources include:*
*   **Biological pollutants:** Damp materials, pets, occupants, outdoor air, and components of climate control systems.
*   **Heavy metals (Lead, Arsenic):** Remodelling of painted surfaces, coal combustion.
*   **Pesticides:** Consumer products and dust tracked from outside.

---

#### **Hazards and Health Effects**

The health hazards of indoor air pollution are profound, particularly in developing countries where the inefficient use of solid fuels is prevalent. The fine particulate matter and toxic gases inflame the airways, impair the immune response, and reduce the oxygen-carrying capacity of the blood. 

**1. Respiratory Hazards**
*   **Acute Lower Respiratory Infections (ALRI) & Pneumonia:** Exposure to household air pollution almost doubles the risk of childhood pneumonia. Over half of ALRI deaths in children under five are directly linked to inhaling particulate matter from solid fuels.
*   **Chronic Obstructive Pulmonary Disease (COPD):** Indoor smoke is responsible for over one-third of premature COPD deaths in adults in low- and middle-income countries. Women exposed to high levels of indoor smoke are 2.3 times more likely to suffer from COPD.
*   **Respiratory malignancies:** Approximately 17% of premature lung cancer deaths in adults are attributable to carcinogens from cooking with solid fuels. 
*   **Tuberculosis:** Prolonged exposure to indoor air pollution increases the susceptibility to tuberculosis.

**2. Cardiovascular and Cerebrovascular Hazards**
*   **Stroke:** Nearly one-quarter of all premature deaths due to stroke (approximately 1.4 million deaths annually) are attributed to chronic exposure to household air pollution.
*   **Ischaemic Heart Disease:** Accounts for roughly 15% to 26% of premature deaths linked to indoor air pollution.

**3. Maternal, Fetal, and Other Systemic Hazards**
*   **Adverse Pregnancy Outcomes:** Exposure is heavily linked to low birth weight and stillbirths.
*   **ENT and Ocular issues:** Associated with an increased risk of developing cataracts, as well as nasopharyngeal and laryngeal cancers.

---

**_Clinical Relevance:_** 
The sheer magnitude of mortality underscores the clinical importance of this topic. An estimated **4.3 million people die prematurely every year** from illnesses directly attributable to household air pollution caused by the inefficient use of solid fuels. Of these deaths, 34% are from strokes, 26% from ischaemic heart disease, 22% from COPD, 12% from pneumonia, and 6% from lung cancer. Clinicians must actively screen for indoor environmental exposures (like chulha use or passive smoking) when managing patients with recurrent respiratory distress, COPD, or unexplained cardiovascular disease.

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
