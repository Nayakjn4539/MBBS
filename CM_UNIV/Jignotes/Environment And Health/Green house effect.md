---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 483
---

# Green house effect

### **The Greenhouse Effect and Global Warming**

The **Greenhouse Effect** is a phenomenon where certain gases in the Earth's atmosphere allow incoming solar radiation (sunlight) to pass through but trap the outgoing heat radiated back from the Earth's surface. This process prevents the Earth from cooling down, much like the glass walls of a greenhouse used to grow plants in cold countries. 

The progressive accumulation of these heat-trapping gases has led to **Global Warming**, which is defined as the continuous increase in the average temperature of the Earth's near-surface air and oceans.

> [!warning] Diagram Alert
> A flowchart or drawing illustrating the Greenhouse Effect, showing solar radiation entering the Earth's atmosphere, bouncing off the surface as infrared heat, and being trapped/reflected back by a thick layer of greenhouse gases

#### **Major Greenhouse Gases (GHGs)**

| Greenhouse Gas | Primary Origin / Source |
| :--- | :--- |
| **Water Vapor** | The most abundant naturally occurring GHG; builds up from the evaporation of water bodies. |
| **Carbon Dioxide (CO2)** | Second highest contributor; primarily produced by the combustion of fossil fuels and large-scale deforestation/forest fires. |
| **Methane (CH4)** | Released from animal husbandry, irrigated agriculture, and oil extraction. |
| **Nitrous Oxide (N2O)** | By-product of burning fossil fuels and ploughing agricultural farm soils. |
| **Ozone (O3)** | Natural protective layer in the upper atmosphere, but acts as a harmful GHG at ground level when produced in excess due to severe smog and air pollution. |
| **Chlorofluorocarbons (CFCs)** | Synthetic chemicals used in refrigerators and air conditioners; also responsible for the depletion of the ozone layer. |

> **Mnemonic to remember Greenhouse Gases:**
> "*<ins>W</ins>ater <ins>C</ins>an <ins>M</ins>ake <ins>N</ins>ature <ins>O</ins>verly <ins>C</ins>ooked!*"
> **W**ater vapor, **C**arbon dioxide, **M**ethane, **N**itrous oxide, **O**zone, **C**FCs.

#### **Impacts and Implications**

The continued emission of greenhouse gases is driving drastic climate changes with far-reaching consequences across multiple domains:

**1. Geometeorological Effects**
*   **Temperature Rise:** Average global temperatures are expected to rise by 2.5°C to 5.5°C over the next 100 years if CO2 levels double.
*   **Melting Glaciers and Sea-Level Rise:** Accelerated melting of ice sheets reduces stored freshwater supplies and causes coastal flooding.
*   **Extreme Weather:** Increased frequency of catastrophic events such as cyclones, massive floods, devastating heatwaves, and droughts.

**2. Ecosystem and Biodiversity Loss**
*   Rapid loss of forests, wetlands, and coral reefs (which are the lifeblood for many marine species), leading to the mass extinction of polar and marine animals. 

**3. Agriculture and Socioeconomic Crisis**
*   Alterations in rainfall and temperature drastically reduce crop yields and agricultural output.
*   This triggers widespread poverty, unemployment, mass migrations, and major social upheavals.

#### **Clinical Relevance: Health Impacts of Global Warming**

*   **Heat-Related Morbidity and Mortality:** Direct exposure to prolonged extreme temperatures leads to an upsurge in heat exhaustion and fatal heat strokes.
*   **Surge in Communicable Diseases:** Floods and cyclones create massive breeding grounds for vectors and contaminate water supplies, greatly increasing the risk of diseases like *Malaria, Dengue, Cholera,* and *Diarrhea*.
*   **Respiratory & Allergic Disorders:** Increased ground-level ozone and smog exacerbate *bronchial asthma, chronic obstructive pulmonary disease (COPD),* and respiratory allergies.
*   **Nutritional Deficiencies:** Agricultural losses directly cause food scarcity, leading to severe undernutrition and starvation, particularly in developing nations.

#### **Prevention, Control, and International Action**

Combating the greenhouse effect requires global intersectoral coordination and aggressive lifestyle modifications:

*   **The Kyoto Protocol:** Adopted in 1997 and enforced in 2005, this international treaty set legally binding targets for industrialized nations to reduce collective GHG emissions (specifically targeting CO2, methane, nitrous oxide, and CFCs) by 5.2% compared to 1990 levels.
*   **Copenhagen Climate-Change Summit (2009):** Aimed to finalize strategies to limit earth-warming emissions beyond 2012 through large-scale lifestyle changes and clean energy initiatives.
*   **Transitioning to Clean Energy:** Reducing reliance on fossil fuels and heavily promoting renewable energy sources like solar and wind power.
*   **Energy Efficiency:** Replacing low-efficiency appliances with new energy-efficient alternatives and enforcing strict emission standards for vehicles and industries.
*   **Afforestation:** Planting trees to act as carbon sinks and halting widespread deforestation.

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
