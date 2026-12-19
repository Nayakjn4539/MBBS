---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 413
---

# Risk factors for road traffic accidents

### **Risk Factors for Road Traffic Accidents (RTAs)**

Road traffic accidents are a complex phenomenon of multiple causation. Up to 90% of the factors responsible for accidents are attributed to human failure. The epidemiological determinants of RTAs are best understood through the triad of **Host (Human), Agent (Vehicle), and Environment (Road and Social)**. 

> [!warning] Diagram Alert
> Epidemiological Triad of Road Traffic Accidents showing the interaction between the Host (Driver/Pedestrian), Agent (Vehicle), and Environment (Road/Weather conditions)

#### **1. Human Factors (Host Factors)**
Human factors are the most critical determinants and are responsible for the vast majority of road traffic accidents.
*   **Demographic Factors:**
    *   **Age:** The younger age group (**15–24 years**) is the most vulnerable.
    *   **Sex:** Males are almost 3 times more likely to be involved and killed in crashes compared to females. 
    *   **Education:** Higher incidence is seen in individuals with lower education levels.
*   **Psycho-social and Behavioral Factors:**
    *   **Risk-taking behavior:** Impulsiveness, aggressiveness, and a false sense of overconfidence.
    *   **Cognitive failures:** Defective judgment, delay in decisions, poor perception, and lack of experience.
    *   **Distracted driving:** Increasing use of mobile phones for calls or text messaging drastically impairs reaction time and lane-keeping ability. Drivers using a mobile phone are roughly **4 times more likely** to crash.
    *   **Family dysfunction and stress:** Heightened emotional tension from home or workplace spills over into driving behavior.
*   **Medical and Physiological Conditions:**
    *   **Sudden illness:** Myocardial infarction (heart attack), epileptic seizures, or hypoglycemic attacks while driving.
    *   **Physical impairments:** Impaired vision or hearing.
    *   **Fatigue:** Sleep deprivation and extreme tiredness severely impair reflexes.
*   **Lack of Body Protection:**
    *   Non-use or improper use of **seat belts** and **safety helmets**.
*   **Substance Abuse (Precipitating Factor):**
    *   **Alcohol and Drugs:** Alcohol is the direct cause of 30-50% of severe road accidents. A Blood Alcohol Concentration (BAC) above **0.04 g/dl** significantly increases crash risk.

#### **2. Vehicular Factors (Agent Factors)**
*   **Speed:** Excessive speed is directly related to both the likelihood of a crash occurring and the severity of its consequences. (e.g., Pedestrians have a <50% chance of survival at impacts >45 km/h).
*   **Poor Maintenance:** Old, poorly maintained vehicles with worn-out tires and defective brakes.
*   **Overloading:** Overloaded buses, trucks, and multi-passenger two-wheelers.
*   **Vehicle Mix:** A disproportionately large number of two- or three-wheelers, which are inherently less stable and more vulnerable.

#### **3. Environmental Factors**
*   **Road Conditions:** Defective or extremely narrow roads, poor street lighting, defective layout of cross-roads, and unmarked speed breakers.
*   **Mixed Traffic:** In developing nations, the lack of segregation means pedestrians, animals, slow-moving vehicles (carts), and fast-moving vehicles all share the same roadway.
*   **Weather Conditions:** Bad weather such as heavy rainfall, fog, or smog drastically reduces visibility and road traction.
*   **Law Enforcement:** Inadequate enforcement of existing traffic laws and a widespread societal disregard for traffic rules.

---

### **Summary Table: Risk Factors for RTAs**

| **Category** | **Specific Risk Factors** |
| :--- | :--- |
| **_Host (Human)_** | 15-24 years of age, Male sex, Alcohol/Drug intoxication, Fatigue, Distracted driving (mobile phones), Impulsiveness, Heart attack/Seizures, Lack of seatbelts/helmets. |
| **_Agent (Vehicle)_** | Excessive speeding, Brake failures, Bald tires, Overloading, Lack of crashworthiness (e.g., absence of laminated glass). |
| **_Environment_** | Potholes, Poor lighting, Unmarked speed breakers, Mixed traffic (animals + fast vehicles), Rain/Fog, Weak law enforcement. |

---

### **Mnemonics to Remember**

**To remember the major RTA Risk Factors:** 
Think of the phrase: **"<u>D</u>runk <u>D</u>rivers <u>A</u>lways <u>S</u>peed <u>O</u>n <u>B</u>ad <u>R</u>oads"**

*   **<u>D</u>**istractions (Mobile phones, texting)
*   **<u>D</u>**rugs & Alcohol (BAC > 0.04 g/dl)
*   **<u>A</u>**ge & Aggression (15-24 years, males, type-A behavior)
*   **<u>S</u>**peeding & Safety gear lack (No seatbelts/helmets)
*   **<u>O</u>**ld, poorly maintained vehicles (Overloaded buses)
*   **<u>B</u>**ad Weather (Fog, rain, smog)
*   **<u>R</u>**oad defects (Narrow roads, mixed traffic, poor lighting)

---

### **Clinical & Public Health Relevance**
*   **Haddon's Matrix:** A foundational public health tool used to analyze RTA injuries. It evaluates the *Host, Agent,* and *Environment* across three time phases: *Pre-event* (preventing the crash, e.g., fixing brakes), *Event* (reducing injury during the crash, e.g., seatbelts/airbags), and *Post-event* (minimizing consequences, e.g., emergency medical response).
*   **The "Golden Hour":** The first 60 minutes following a severe road traffic accident. Rapid triage, resuscitation, and transport to a specialized trauma center within this window drastically reduce case fatality rates.
*   **Triage Colors in Accidents:** On the accident scene, patients are sorted to prioritize care: **Red** (Immediate life-threatening), **Yellow** (Urgent but stable), **Green** (Ambulatory/Minor), and **Black** (Dead/Moribund).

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
