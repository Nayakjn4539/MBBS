---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 455
---

# What are the sources and effects of radiation

### **Sources of Radiation**

Radiation is an inherent part of the human environment, classified broadly into natural and man-made sources. 

| **Category** | **Sub-types** | **Details and Examples** |
| :--- | :--- | :--- |
| **Natural Sources** | Cosmic Rays | Originate in outer space and weaken as they pass through the atmosphere. Exposure is significantly higher at greater altitudes (e.g., commercial jet pilots). |
| | Environmental | **Terrestrial:** Radioactive elements like thorium, uranium, radium, and Potassium-40 naturally present in soil, rocks, and buildings (e.g., radioactive sands in Kerala, India). <br> **Atmospheric:** Radioactive gases like radon and thoron. |
| | Internal | Minute quantities of radioactive matter stored directly in body tissues, such as Potassium-40, Carbon-14, and Strontium-90. |
| **Man-Made Sources** | Medical & Dental | X-rays and radioisotopes used for diagnostic and therapeutic purposes. *This is the greatest man-made source of radiation exposure to the general population*. |
| | Occupational | Workers in X-ray departments, radioactive ore mining, and those handling luminous dials or radio-active paints. |
| | Nuclear Fallout | Nuclear explosions release immense energy and radioactive substances (Carbon-14, Iodine-131, Cesium-137, Strontium-90) that float down to earth and can enter the food chain. |
| | Miscellaneous | Everyday appliances and tools like television sets, radioactive dial watches, luminous markers, and isotope-tagged products. |

**Mnemonic to remember Man-Made Sources of Radiation:**
**MON**ey **M**atters!
* **M**edical & Dental
* **O**ccupational 
* **N**uclear fallout
* **M**iscellaneous

### **Types of Radiation**

1. **<u>Ionizing Radiation:</u>** Has the ability to penetrate tissues, deposit energy within them, and cause cellular ionization.
   * *Electromagnetic:* X-rays (man-made) and Gamma rays (emitted spontaneously during disintegration). They have short wavelengths and deep-penetrating power.
   * *Corpuscular:* Alpha particles, Beta particles (electrons), and Protons. *Alpha particles are 10 times more harmful than X-rays* but have low penetrating force; they are highly dangerous if the radioactive substance is ingested or inhaled into the body.
2. **<u>Non-Ionizing Radiation:</u>** Electromagnetic radiation with longer wavelengths and lesser energy. This includes Ultraviolet (UV) radiation, visible light, infrared, microwave, and radiofrequency radiation.

> [!warning] Diagram Alert
> A flowchart showing the classification of Radiation into Ionizing (Electromagnetic vs. Corpuscular) and Non-Ionizing forms

### **Biological Effects of Radiation**

The biological impact of ionizing radiation depends on the dose, duration of exposure, and the sensitivity of the tissues involved. Highly sensitive cells include lymphocytes, bone marrow cells, and gonadal cells. The effects are broadly categorized into Somatic and Genetic effects.

#### **1. Somatic Effects**
These are the effects that become manifest within the lifespan of the irradiated individual.
* **Immediate (Acute) Effects:** Result from high-dose exposure over a short period.
  * *Radiation sickness*.
  * *Acute radiation syndrome*.
* **Delayed (Chronic) Effects:** Result from low-dose exposure over an extended period.
  * *Leukaemia*.
  * *Carcinogenesis* (Lung, skin, thyroid, and bone cancers).
  * *Foetal developmental abnormalities* (e.g., microcephaly and congenital malformations if a pregnant mother is exposed to pelvic X-rays).
  * *Shortening of life span*.

**Mnemonic to remember Delayed Somatic Effects:**
**L**ittle **C**hildren **F**ear **S**piders
* **L**eukaemia
* **C**arcinogenesis
* **F**oetal abnormalities
* **S**hortening of life

#### **2. Genetic Effects**
These effects result from chromosomal injury and manifest in the more or less remote offspring of the irradiated person.
* **Chromosome mutations:** Often associated with sterility.
* **Point mutations:** Affects individual genes. Radiation mutations are usually recessive, leading to foetal death during gestation in 95% of cases or manifesting in future generations.

### **Clinical Relevance: Dose-Response of Acute Radiation Exposure**

* **< 5 rad:** No immediate observable clinical effects.
* **5 - 50 rad:** Slight blood changes detectable by medical evaluation.
* **50 - 150 rad:** Nausea, fatigue, vomiting; slight blood changes.
* **150 - 1,100 rad:** Severe blood changes appear immediately. At 300-500 rad, up to 50% of exposed individuals will die within 60 days due to the destruction of blood-forming organs (bone marrow).
* **1,100 - 2,000 rad:** 100% probability of death within 1-2 weeks due to the total destruction of the gastrointestinal system.
* **> 2,000 rad:** The central nervous system ceases to function; death is certain and rapid.

### **Prevention and Protection against Radiation Hazards**

* **Permissible Limits:** The maximum permissible dose of occupational exposure to ionizing radiation is set at *5 rems per year* for the whole body of an occupational worker, and *0.5 rems per year* for the general public.
* **Shielding:** Proper use of lead shields, thick concrete walls, and lead-rubber aprons. An apron with 0.5 mm of lead reduces the intensity of scattered X-rays by over 90%.
* **Distance:** The intensity of exposure varies inversely with the square of the distance from the source. Operators should maintain maximum possible distance.
* **Monitoring:** Workers must consistently wear a *film badge* or *pocket dosimeter* to track accumulated exposure.
* **Medical Supervision:** Routine blood counts and medical check-ups must be mandated. Pregnant women and children must be strictly barred from areas of continuous radiation exposure to prevent foetal damage.

> [!warning] Diagram Alert
> Illustration demonstrating the core principles of radiation protection: Time, Distance, and Shielding (showing a lead apron and a thick concrete wall)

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
