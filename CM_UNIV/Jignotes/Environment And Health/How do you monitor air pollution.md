---
status: Exam
tags: []
subject: Community medicine
topic: Environment And Health
up: 448
---

# How do you monitor air pollution

### **Monitoring of Air Pollution**

Monitoring air pollution is a critical environmental health activity aimed at measuring the severity of pollution, issuing timely warnings, and evaluating the effectiveness of control measures. The **three best indicators** of air pollution are *sulphur dioxide, smoke, and suspended particles*.

#### **1. Common Indices for Air Pollution Monitoring**
Air pollution is measured systematically using several standardized indices and physical collection methods.

| **Indicator / Index** | **Measurement Method & Description** |
| :--- | :--- |
| **Sulphur Dioxide (SO2) Concentration** | It is a major contaminant in urban and industrial areas. Its concentration is estimated routinely in almost all air pollution surveys. |
| **Smoke or Soiling Index** | A known volume of air is filtered through a white filter paper under specified conditions. The resulting dark stain is measured by a photoelectric meter and expressed as micrograms/cubic meter or *Coh units* (Coefficient of haze per 1,000 linear feet). |
| **Dust Fall** | Heavy particles in the air that settle down by gravity are collected in deposit gauges. The amount collected per month is calculated and expressed in *tonnes/sq km/month*. |
| **Suspended Particulate Matter (SPM)** | Minute particles suspended as fine dust and soot are measured in milligrams or micrograms per cubic meter of air. They are small enough to reach the alveoli. |
| **Coefficient of Haze** | A factor widely used (especially in the USA) for assessing the amount of smoke or other aerosol interference in the air. |

> **💡 Mnemonic to remember Air Pollution Indicators:**
> **S**uper **S**ad **S**tudents **A**lways **D**espise **C**hemistry
> * **S** – **S**ulphur dioxide concentration
> * **S** – **S**moke (Soiling) index
> * **S** – **S**uspended particulate matter
> * **A** – **A**ir pollution index (AQI)
> * **D** – **D**ust fall
> * **C** – **C**oefficient of haze

#### **2. National Air Quality Monitoring Programme (NAQMP) & AQI**
In India, air quality is monitored by the **Central Pollution Control Board (CPCB)** under the Ministry of Environment, Forest & Climate Change. 

**Air Quality Index (AQI):**
An arbitrary index that takes into account the concentration of multiple pollutants to provide a single measure of the severity of pollution. The AQI measures **8 primary parameters**:
1. Particulate Matter 10 (PM 10)
2. Particulate Matter 2.5 (PM 2.5)
3. Ozone (O3)
4. Sulphur dioxide (SO2)
5. Nitrogen dioxide (NO2)
6. Carbon monoxide (CO)
7. Lead (Pb) - *The only metallic gas measured*
8. Ammonia (NH3)

**Standard AQI Grading:**
* **< 50:** Good
* **51 – 100:** Satisfactory
* **201 – 300:** Poor
* **301 – 400:** Very Poor
* **> 400:** Severe

> [!warning] Diagram Alert
> Flowchart showing the 8 components of the Air Quality Index feeding into a central AQI calculation, color-coded by severity from Good (Green) to Severe (Dark Red)

#### **3. Biological Indicators**
In addition to chemical and physical monitoring, biological indicators are highly sensitive to changes in air quality.
* ***Lichens* are the BEST biological indicator of air pollution**, as they are highly susceptible to sulphur dioxide and will not grow in heavily polluted areas. 

#### **4. 🩺 Clinical Relevance & Health Hazards**
Continuous monitoring is necessary because the fluctuations in air pollution directly correspond with spikes in morbidity and mortality in the community.
* **Immediate (Acute) Effects:** Acute bronchitis, sudden exacerbation of asthma, conjunctivitis, and in severe instances of smog, death by suffocation.
* **Delayed (Chronic) Effects:** Chronic Obstructive Pulmonary Disease (COPD), emphysema, respiratory allergies, and lung cancer.
* **Specific Toxin Effects:** Elevated ambient lead (Pb) levels from vehicular exhaust correlate with impaired neuropsychological development, lower IQ, and behavioral difficulties in children. Carbon monoxide reduces the oxygen-carrying capacity of blood by forming carboxyhemoglobin, heavily impacting those with underlying cardiovascular conditions.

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
