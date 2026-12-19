---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Chronic Non Communicable Diseases And Conditions
up: 199
---

# Web of Causation for accidents

### Web of Causation (Multifactorial Causation) for Accidents

> [!warning] Diagram Alert
> Flowchart depicting the Web of Causation/Multiple Causation model for Road Traffic Accidents, showing the complex interaction and convergence of Human Factors, Environmental Factors, and Precipitating Factors leading to the final event of an Accident.

Accidents are a complex phenomenon of **<u>multifactorial causation</u>**. Unlike simple infectious diseases, they do not arise from a single isolated cause. Instead, they occur due to an intricate web of interactions between the host (human), the agent (vehicle/energy transfer), and the environment. Up to **90%** of the factors responsible for accidents are attributed to **human failure**.

#### 1. Components of the Web of Causation
The aetiological factors responsible for the occurrence of accidents are broadly classified into three categories:

**A. Human Factors (The Host)**
*   **Demographics:** Younger age groups (15–24 years) are the most vulnerable; males are more commonly involved than females.
*   **Education & Awareness:** Higher incidence is seen in populations with lower education levels and a lack of knowledge regarding injury risks.
*   **Medical Conditions:** Sudden illness, heart attacks, impaired vision, and profound fatigue.
*   **Psycho-social Factors & Behavior:** Risk-taking behavior, impulsiveness, aggressiveness, defective judgment, delayed decision-making, poor perception, and family dysfunction.
*   **Lack of Body Protection:** Non-usage of essential safety gear like helmets and safety belts.

**B. Environmental Factors (The Physical & Social Environment)**
*   **Relating to the Road:** Defective and narrow roads, poor street lighting, defective layout of cross-roads and speed-breakers, and lack of familiarity with the route.
*   **Relating to the Vehicle:** Excessive speed, old or poorly maintained vehicles, overloaded buses, large numbers of 2- or 3-wheelers, and low driving standards.
*   **General Environment:** Bad weather conditions (fog, rain) and mixed traffic (sharing of the roadway by fast-moving vehicles, slow-moving carts, pedestrians, and animals).
*   **Administrative:** Inadequate enforcement of existing traffic laws and safety regulations.

**C. Precipitating Factors (The Triggers)**
*   **Substance Use:** Consumption of alcohol and drugs.
*   **Psychological State:** Heightened emotional tension.
*   **Situational Triggers:** Special traffic conditions, social pressure (e.g., peer pressure when travelling in groups), and the use of stolen vehicles.

---

### Mnemonic to Remember Accident Causation
Use the mnemonic **"CRAZY DRIVER"** to recall the web of factors leading to an accident:
*   **C** - **C**onditions (Medical illness, fatigue, impaired vision)
*   **R** - **R**isk-taking behavior & Rule-breaking
*   **A** - **A**ge (15-24 years) & Aggressiveness 
*   **Z** - **Z**ero protection (No helmets/seatbelts)
*   **Y** - **Y**outh (Lack of experience)
*   **D** - **D**rinking (Alcohol & Drugs)
*   **R** - **R**oad defects (Poor lighting, narrow roads)
*   **I** - **I**mpulsiveness
*   **V** - **V**ehicular defects (Poor maintenance, speeding)
*   **E** - **E**motional tension & Environmental weather
*   **R** - **R**esistance to laws (Inadequate enforcement)

---

### Prevention and Analysis: The Haddon Matrix
The **Haddon Matrix** is the most successful epidemiological framework used to analyze injury causation and develop a three-tiered approach to accident prevention. It divides the event into three time phases and analyzes them against epidemiological factors. 

| Phase | Host (Human) | Agent / Vehicle | Physical Environment | Socio-economic Environment |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Event** *(Primary Prevention)* | Driver ability, training, alcohol intoxication, attitude towards speeding. | Maintenance of brakes/tires, vehicle inspection, correct installation of child restraints. | Adequate roadway markings, visibility of road hazards, road design. | Public attitudes to drink driving, enforcement of safety legislations. |
| **Event** *(Secondary Prevention)* | Human tolerance to crash forces, wearing of seatbelts/helmets. | Crashworthiness of the vehicle (e.g., airbags, crush space), safety of child restraints. | Presence of fixed objects near roadway, use of flammable building materials. | Enforcement of mandatory seatbelt and child restraint use. |
| **Post-Event** *(Tertiary Prevention)* | Crash victim's general health status, conditions affecting energy tolerance. | Petrol tanks designed to minimize post-crash fires. | Availability and rapidity of effective emergency medical response (ambulances). | Public support for trauma care, funding for emergency medical and rehabilitation services. |

---

### 🚨 Clinical Relevance: Emergency Care and Triage
When the web of causation culminates in a mass-casualty accident, the immediate clinical priority shifts to emergency care starting at the accident site. 

**Triage** is the cornerstone of disaster and accident management. It consists of rapidly classifying the injured based on the *severity of their injuries and the likelihood of their survival* to assign priorities for medical care and transport. The principle of *"first come, first treated"* is **never** followed in these situations.

**Standard Four-Color Triage Code:**
1.  **Red (Highest Priority):** Needs immediate resuscitation or limb/life-saving surgery within the next 6 hours.
2.  **Yellow (High Priority):** Needs possible resuscitation or limb/life-saving surgery within the next 24 hours.
3.  **Green (Low Priority):** Minor illnesses; these are **ambulatory** patients.
4.  **Black (Least Priority):** Dead and moribund patients.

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
