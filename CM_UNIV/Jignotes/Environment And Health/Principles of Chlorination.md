---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 459
---

# Principles of Chlorination

<u>**Principles of Chlorination**</u>

The mere addition of chlorine to water does not equate to effective chlorination. To ensure safe and wholesome water for the community, strict adherence to the following fundamental principles is required:

1. **Water Clarity (Absence of Turbidity)**
   * The water to be chlorinated must be absolutely *clear and free from turbidity*. 
   * Turbidity impedes efficient chlorination because particulate matter protects microorganisms from the disinfectant action of chlorine.

2. **Estimation of Chlorine Demand**
   * The **chlorine demand** of the specific water must be estimated prior to chlorination. 
   * *Definition:* It is the difference between the amount of chlorine added and the amount of residual chlorine remaining at the end of a specific contact period (usually 60 minutes) at a given temperature and pH. This is the amount required to oxidize organic matter and destroy bacteria.

3. **Adequate Contact Period**
   * The presence of free residual chlorine for a *contact period of at least one hour* is strictly essential to effectively kill bacteria and viruses.

4. **Minimum Free Residual Chlorine (FRC)**
   * The minimum recommended concentration of free residual chlorine is **0.5 mg/L (ppm)**. 
   * This residual provides a crucial *margin of safety* against subsequent microbial contamination that may occur during storage and distribution.

5. **Calculation of Correct Dose**
   * The exact amount of chlorine to be added is calculated mathematically:
   * **Correct Dose = Chlorine Demand + Free Residual Chlorine (0.5 mg/L)**.

---

<u>**Mechanism of Action**</u>

* When chlorine is added to water, it reacts to form hydrochloric acid (HCl) and **hypochlorous acid (HOCl)**.
* The primary disinfecting action is driven by **hypochlorous acid (HOCl)**, which is *70 to 80 times more effective* than the hypochlorite ion (OCl-).
* **Optimal pH:** Chlorine acts best as a disinfectant when the **pH of water is around 7**. If the pH exceeds 8.5, it becomes highly unreliable because the potent HOCl rapidly ionizes into the much weaker OCl- ions.

---

<u>**Factors Affecting Efficacy of Chlorination**</u>

* **pH and Temperature:** Efficacy significantly drops at low temperatures and high pH levels.
* **Organic Matter:** High organic content and presence of metals increase the chlorine demand, leaving less free chlorine available for disinfection.
* **Pathogen Resistance:** While highly effective against vegetative bacteria and viruses (like Hepatitis A and Polio at adequate doses), standard chlorination is *ineffective* against bacterial spores, protozoal cysts (e.g., *Giardia*, *Entamoeba*), helminthic ova, and cyclops. 

---

> [!warning] Diagram Alert
> A line graph demonstrating the "Phases of Chlorination" curve. The X-axis represents 'Chlorine Added (ppm)' and the Y-axis represents 'Chlorine Residual (ppm)'. The graph should display the initial destruction of chlorine by reducing compounds, the formation of chloramines (combined residual), the destruction of chloramines, and finally the "Break-Point" dip, followed by a steep upward slope indicating the accumulation of Free Residual Chlorine.

---

<u>**Free Residual Chlorine (FRC) Requirements**</u>

| Water Type / Condition | Recommended Minimum FRC | Contact Period |
| :--- | :--- | :--- |
| Routine Drinking Water | **> 0.5 mg/L (ppm)** | 1 hour |
| Water Bodies (Post-Disaster) | **> 0.7 mg/L (ppm)** | 1 hour |
| Swimming Pool Sanitation | **> 1.0 mg/L (ppm)** | 1 hour |

---

<u>**Mnemonic for the Principles of Chlorination**</u>

**C**razy **D**ogs **C**an **F**ind **D**inosaurs!
* **C** - **C**larity (Water must be free of turbidity)
* **D** - **D**emand (Estimate the Chlorine Demand)
* **C** - **C**ontact Time (Allow a minimum 1 hour contact period)
* **F** - **F**RC (Maintain Free Residual Chlorine of 0.5 mg/L)
* **D** - **D**ose (Correct Dose = Demand + FRC)

---

<u>**Clinical & Public Health Relevance**</u>

* **Epidemic Control:** Routine chlorination acts as the primary barrier preventing large-scale outbreaks of critical faecal-oral and water-borne diseases like *Cholera, Typhoid fever, Shigellosis, and Viral Hepatitis A & E*. 
* **Disaster Management:** During natural disasters (floods, earthquakes), the risk of massive water contamination skyrockets. The foremost step in disease prevention post-disaster is super-chlorination of all water bodies to maintain a higher residual level of **> 0.7 mg/L**, effectively preventing deadly gastroenteritis epidemics.
* **Toxicity and Carcinogens:** If chlorination is improperly managed and break-point chlorination is not fully achieved, it can lead to the formation of halogenated compounds (e.g., trihalomethanes like chloroform), which are suspected human carcinogens. Accurate estimation of chlorine demand using Horrock's apparatus prevents this hazard.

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
