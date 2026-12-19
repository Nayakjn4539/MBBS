---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 441
---

# Discuss the causes of air pollution in detail

### **Causes of Air Pollution**

Air pollution arises from various sources where excessive concentrations of foreign matter in the outdoor atmosphere become harmful to humans or their environment. 

**Mnemonic to remember the sources:** 
***A**ll **I**diots **D**o **T**errible **M**istakes*

**1. A - <u>A</u>utomobiles:**
*   They are the major source of air pollution in urban areas.
*   Motor vehicles emit hydrocarbons, carbon monoxide (CO), lead, nitrogen oxides, and particulate matter. 
*   Diesel engines, especially when badly adjusted, emit black smoke and foul-smelling fumes.
*   In strong sunlight, hydrocarbons and oxides of nitrogen convert into secondary "photochemical" oxidants.

**2. I - <u>I</u>ndustries:**
*   Combustion of fuel for heat and power produces smoke, sulfur dioxide ($SO_2$), nitrogen oxides, and fly ash.
*   *Petrochemical industries* generate hydrogen fluoride, hydrochloric acid, and organic halides.
*   Industries typically discharge their toxic wastes from high chimneys at high temperatures and speeds.

**3. D - <u>D</u>omestic Sources:**
*   Domestic combustion of coal, wood, or oil is a major source of smoke, dust, $SO_2$, and nitrogen oxides.

**4. T - <u>T</u>obacco Smoking:**
*   It is the most direct and important source of air pollution affecting individual health.
*   Includes both active smoking and passive smoking (inhaling smoke produced by others).

**5. M - <u>M</u>iscellaneous:**
*   Includes burning refuse, incinerators, and pesticide spraying.
*   *Natural sources:* Wind-borne dust, fungi, molds, and bacteria.
*   Nuclear energy programs and radioactive fallout.

---

### **Prevention and Control of Air Pollution**

The World Health Organization (WHO) recommends specific procedures for the prevention and control of air pollution. 

**Mnemonic to remember prevention strategies:** 
***C**ontrol **R**equires **D**rastic **L**egal **I**nterventions*

**1. C - <u>C</u>ontainment:**
*   Prevention of the escape of toxic substances into the ambient air.
*   Achieved by engineering methods such as enclosure, ventilation, and air cleaning. 
*   Development and use of "arresters" and *electrostatic precipitators* are highly effective in removing contaminants and fly ash.

**2. R - <u>R</u>eplacement:**
*   Replacing a technological process that causes air pollution with a new, cleaner process.
*   *Examples:* Increased use of electricity, solar power, and natural gas in place of coal; shifting to unleaded petrol to reduce lead emissions.

**3. D - <u>D</u>ilution:**
*   Diluting the concentration of pollutants so they can be removed by natural means, provided it is within the self-cleaning capacity of the environment.
*   Achieved by establishing **"green belts"** (thickly planted trees and bushes) between industrial and residential areas. Vegetation readily removes certain pollutants.

**4. L - <u>L</u>egislation:**
*   Enacting laws to control air pollution. Legislation typically covers the height of chimneys, enforcement of ambient air quality standards, and the creation of smokeless zones.
*   *In India:* **The Air (Prevention and Control of Pollution) Act, 1981** was enacted to decrease the nuisance of air pollution.

**5. I - <u>I</u>nternational Action:**
*   WHO has established an international network of laboratories for continuous monitoring and study of air pollution.
*   Centers located in London, Washington, Moscow, Tokyo, and Nagpur issue warnings about air pollution trends and required actions.

> [!warning] Diagram Alert
> A flowchart illustrating the 5 major sources of air pollution converging into a central "Air Pollution" node, which then branches out into the 5 WHO-recommended prevention strategies (Containment, Replacement, Dilution, Legislation, International Action).

---

### **Clinical Relevance**

Exposure to air pollution affects both the respiratory and cardiovascular systems. Vulnerable groups include the elderly, children, smokers, and individuals with chronic respiratory illnesses.

*   **Immediate (Acute) Effects:** Intense air pollution directly impacts the respiratory system resulting in acute bronchitis and, in severe cases, death by suffocation (as seen in the 1952 London smog epidemic). 
*   **Delayed (Chronic) Effects:** Chronic bronchitis, bronchial asthma, emphysema, lung cancer, and respiratory allergies. 
*   **Specific Toxicities:** 
    *   *Carbon Monoxide (CO):* Causes asphyxia by forming carboxyhemoglobin, significantly reducing oxygen delivery to tissues.
    *   *Sulfur Dioxide ($SO_2$):* Acts as a powerful irritant causing bronchiolar smooth muscle spasm, coughing, and exacerbation of COPD and asthma.
    *   *Lead:* Impairs neuropsychological development in children, resulting in loss of IQ and behavioral difficulties.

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
