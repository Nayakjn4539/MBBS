---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 460
---

# Discuss the sources. Hazards and prevention of indoor

### Sources of Indoor Air Pollution

Indoor air pollution originates from a combination of outdoor sources and specific indoor activities, contributing significantly more to population exposure than the outdoor environment. The major sources worldwide include the combustion of solid fuels indoors, tobacco smoking, emissions from construction materials and furnishings, and improper maintenance of ventilation systems.

**Mnemonic to remember Indoor Air Pollutants:** 
***C MORON SCARF***

| Pollutant | Major Indoor Sources |
| :--- | :--- |
| **C** - **C**arbon monoxide | Combustion equipment, stoves, gas heaters |
| **M** - **M**ineral fibres | Home appliances |
| **O** - **O**rganic vapours | Solvents, adhesives, resins, aerosols (e.g., benzene, toulidine) |
| **R** - **R**adon & daughters | Building and construction materials, soil under buildings |
| **O** - **O**zone | Electric arcing, UV light |
| **N** - **N**itrogen dioxide | Gas cookers, cigarettes, fuel combustion |
| **S** - **S**ulphur dioxide | Coal combustion |
| **C** - **C**arbon dioxide | Combustion, human respiration |
| **A** - **A**sbestos | Insulation, fire-proofing, remodelling/demolition materials |
| **R** - **R**espirable particles | Tobacco smoke, traditional stoves, cleaning operations, aerosols |
| **F** - **F**ormaldehyde | Particle board, carpet adhesives, insulation |

*Note: Other pollutants include biological pollutants (damp materials, pets, climate control systems), heavy metals like lead (painted surfaces), and pesticides (dust from outside).*

---

### Hazards and Health Effects

Exposure to household air pollution is responsible for approximately **4.3 million premature deaths annually** due to the inefficient use of solid fuels. Small particulate matter and other pollutants inflame the airways, impair the immune response, and reduce the oxygen-carrying capacity of the blood.

**1. Respiratory System Effects**
*   **Acute Lower Respiratory Infections (ALRI):** Exposure to indoor smoke *almost doubles* the risk of childhood pneumonia. Over 50% of ALRI deaths in children under 5 are attributed to particulate matter inhaled from household solid fuels.
*   **Chronic Obstructive Pulmonary Disease (COPD):** Accounts for over one-third of premature deaths from COPD in adults in low- and middle-income countries. Women using solid fuels are **2.3 times** more likely to suffer from COPD than those using cleaner fuels.
*   **Lung Cancer:** Approximately 17% of annual premature lung cancer deaths in adults are attributable to carcinogens from cooking with solid fuels. The risk is notably higher in women due to their primary role in food preparation.

**2. Cardiovascular System Effects**
*   **Stroke:** Nearly 25% of all premature deaths due to stroke (approx. 1.4 million annually) are linked to chronic exposure to household air pollution.
*   **Ischaemic Heart Disease (IHD):** Accounts for roughly 15% of all IHD-related deaths (over a million premature deaths annually).

**3. Other Systemic Effects**
*   **Pregnancy Outcomes:** Strongly linked to adverse pregnancy outcomes, especially **low birth weight** and stillbirths.
*   **Miscellaneous:** Increased incidence of tuberculosis, cataracts, and nasopharyngeal/laryngeal cancers.

> **Clinical Relevance:** 
> When evaluating a child presenting with recurrent Acute Respiratory Infections (ARIs) or a non-smoking adult female presenting with early-onset COPD, always take a detailed *environmental history* including the type of cooking fuel used at home (e.g., biomass, wood, cow dung), the location of the kitchen, and indoor smoking habits.

> [!warning] Diagram Alert
> Flowchart depicting the transition of indoor air pollutants to specific systemic diseases, categorizing them into Respiratory (ALRI, COPD, Cancer), Cardiovascular (Stroke, IHD), and Obstetric (Low Birth Weight, Stillbirths)

---

### Prevention and Control

Interventions must target the source, ventilation, and human behavior to effectively mitigate indoor air pollution.

**1. Source Control and Fuel Modification**
*   **Substitution:** Replace highly polluting biomass/solid fuels with cleaner alternatives such as electricity, natural gas (LPG), or biogas. 
*   **Smokeless Chulhas:** Promotion and installation of smokeless *chulhas* (stoves) and National Biomass Cookstoves Programmes to ensure better combustion efficiency and redirect smoke outdoors.
*   **Legislation:** Strict enforcement of laws prohibiting indoor smoking in public and workplaces.

**2. Improved Ventilation**
*   **Natural Ventilation:** Ensure adequate cross-ventilation in houses (windows and doors should constitute at least 2/5th of the floor area).
*   **Mechanical Ventilation:** Use of exhaust fans, especially in kitchens and bathrooms, to actively extract vitiated air, smoke, and moisture to the outdoors.

**3. Air Cleaning and Biological Purification**
*   **Indoor Plants:** Air in tightly sealed modern buildings can be up to 100 times more polluted than outdoor air. Specific indoor plants offer excellent protection against toxic synthetic chemicals:
    *   *Spider plants* and *Golden pothos* are highly effective against **formaldehyde** (from plywood, carpets, insulation).
    *   *Gerbera daisies* and *Chrysanthemums* eradicate **benzene** (a carcinogen found in paints, varnishes, tobacco smoke).
    *   *Peace lilies* target **trichloroethylene**.
*   **Filters:** Use of High Efficiency Particulate Arresting (HEPA) filters to trap fine particulate matter.

**4. Health Education and Behavioral Change**
*   Educating families on the hazards of indoor smoke, the necessity of keeping children away from the cooking area during food preparation, and promoting "sleep hygiene" by reducing indoor pollutant generation.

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
