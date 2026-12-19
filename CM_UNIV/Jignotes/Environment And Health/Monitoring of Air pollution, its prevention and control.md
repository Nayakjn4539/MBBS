---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 450
---

# Monitoring of Air pollution, its prevention and control

### **Monitoring of Air Pollution**

Monitoring the air quality is essential to assess the level of atmospheric contamination and to trigger appropriate public health alerts. The monitoring is done both via chemical/physical indicators and biological indicators.

**1. Chemical and Physical Indicators:**
*   **<u>Sulphur Dioxide ($SO_2$)</u>:** This is the **best indicator** of air pollution. It is routinely measured in all pollution surveys.
*   **<u>Smoke or Soiling Index</u>:** A known volume of air is filtered through white filter paper, and the resulting stain is measured using a photoelectric meter. 
*   **<u>Dust Fall / Grit Measurement</u>:** Heavy particles that settle down by gravity are collected in deposit gauges and measured in *tonnes/sq km/month*.
*   **<u>Suspended Particulate Matter (SPM)</u>:** Extremely fine dust and soot (like $PM_{10}$ and $PM_{2.5}$) are measured in micrograms per cubic meter ($\mu g/m^3$).
*   **<u>Coefficient of Haze</u>:** Used to assess the amount of smoke or aerosols in the air causing reduced visibility.
*   **<u>Air Quality Index (AQI)</u>:** An arbitrary index measuring severity. In India, the Central Pollution Control Board (CPCB) measures 8 core pollutants for AQI: **$PM_{10}$, $PM_{2.5}$, $SO_2$, $NO_2$, $CO$, $O_3$ (Ozone), $NH_3$ (Ammonia), and $Pb$ (Lead)**. 

**2. Biological Indicator:**
*   **<u>Lichens</u>:** These are the **best biological indicators** of air pollution. They are highly sensitive to $SO_2$ and simply fail to grow in heavily polluted areas.

> **Mnemonic for Monitoring Parameters:**
> **S**ad **S**mokers **D**on't **C**are **A**bout **P**ollution
> *   **S** = **S**ulphur Dioxide
> *   **S** = **S**moke / Soiling Index
> *   **D** = **D**ust fall
> *   **C** = **C**oefficient of Haze
> *   **A** = **A**ir Quality Index (AQI)
> *   **P** = **P**articulate Matter ($PM_{10}$, $PM_{2.5}$)

---

### **Air Quality Index (AQI) Scoring**

| AQI Score | Air Quality Category | Public Health Impact |
| :--- | :--- | :--- |
| **0 – 50** | Good | Minimal or no health impacts. |
| **51 – 100** | Satisfactory | Minor breathing discomfort to sensitive people. |
| **101 – 200** | Moderate | Breathing discomfort to people with lung/heart disease. |
| **201 – 300** | Poor | Breathing discomfort to most people on prolonged exposure. |
| **301 – 400** | Very Poor | Respiratory illness on prolonged exposure. |
| **> 400** | Severe | Affects healthy people and seriously impacts those with existing diseases. |

---

### **Prevention and Control of Air Pollution**

The World Health Organization (WHO) recommends a robust 5-point strategy for the prevention and control of air pollution.

> [!warning] Diagram Alert
> A flowchart demonstrating the WHO 5-point strategy (Containment, Replacement, Dilution, Legislation, International Action) and their respective practical examples for Air Pollution Control.

**1. Containment**
This involves preventing the escape of toxic substances into the ambient air directly at the source.
*   **Engineering Methods:** Enclosure of the polluting processes, establishing proper exhaust ventilation, and applying air-cleaning techniques.
*   **Arrestors:** Installation of **electrostatic precipitators** (e.g., in thermal power plants to arrest fly ash) and scrubbers. 

**2. Replacement**
This entails replacing a highly polluting technological process or fuel with a cleaner, new alternative.
*   Replacing coal and wood with **electricity or natural gas (CNG)** for industrial and domestic use.
*   Use of **unleaded petrol** instead of leaded fuel to completely eliminate lead pollution from vehicular exhaust.

**3. Dilution**
Dilution works as long as the pollution stays within the environment's self-cleansing capacity.
*   **Green Belts:** Establishing wide green belts of dense trees (e.g., Neem, Banyan) between industrial zones and residential areas. Vegetation acts as a natural sink by absorbing certain pollutants.

**4. Legislation**
Strong legal frameworks enforced by the state to control the emission of pollutants.
*   *The Air (Prevention and Control of Pollution) Act, 1981* in India.
*   Strict enforcement of vehicular emission norms (e.g., Bharat Stage standards).
*   Regulations governing the **height of chimneys**, creation of **smokeless zones**, and regular inspection of industrial emissions.

**5. International Action**
Air pollution recognizes no geographical boundaries, making global cooperation vital.
*   WHO has established a global network of laboratories for continuous monitoring. 
*   International treaties and protocols (e.g., **Kyoto Protocol**) aim to reduce greenhouse gas emissions like $CO_2$ and CFCs globally.

> **Mnemonic for WHO 5-Point Control Strategy:**
> **C**razy **R**ats **D**estroy **L**arge **I**ndustries
> *   **C** = **C**ontainment
> *   **R** = **R**eplacement
> *   **D** = **D**ilution
> *   **L** = **L**egislation
> *   **I** = **I**nternational Action

#### **Special Measures for Vehicular Pollution**
*   **Catalytic Converters:** Fitted to the tailpipe; they oxidize harmful Carbon Monoxide ($CO$) and hydrocarbons into harmless $CO_2$ and $H_2O$. (Must be used with lead-free petrol, as lead ruins the catalyst).
*   **Four-Stroke Engines:** Provide better fuel efficiency and release significantly less unburnt fuel compared to two-stroke engines.
*   **Traffic Management:** Reducing congestion and enforcing strictly demarcated lanes helps minimize localized smog.

---

### **Clinical Relevance**
*   **Acute Effects:** Immediate exposure to heavy smog or high levels of $SO_2$ leads to acute bronchitis, mucosal irritation, bronchiolar smooth muscle spasm, and in extreme cases (e.g., the 1952 London Smog), asphyxiation and death. High $CO$ exposure rapidly causes carboxyhemoglobinemia, starving tissues of oxygen.
*   **Chronic Effects:** Long-term exposure to particulate matter and $NO_2$ leads to Chronic Obstructive Pulmonary Disease (COPD), bronchial asthma, emphysema, and an increased risk of lung cancer (due to carcinogenic polycyclic aromatic hydrocarbons).
*   **Lead Toxicity:** If leaded fuel is used, airborne lead settles and is inhaled/ingested, causing Plumbism. Watch for **Burtonian lines** (blue lines on gums), microcytic anemia with **basophilic stippling**, and severe encephalopathy/IQ reduction in children.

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
