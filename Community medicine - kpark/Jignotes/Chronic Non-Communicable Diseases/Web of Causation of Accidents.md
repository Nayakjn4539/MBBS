---
status: pending
tags: []
subject: Community medicine - kpark
topic: Chronic Non-Communicable Diseases
up: 97.1
Date: 2026-02-16
Time: 19:05
video link:
---
### **Web of Causation: Accidents**

Accidents are no longer considered purely "accidental" or random events. They follow the same epidemiological pattern as diseases, resulting from the complex interaction of **Agent**, **Host**, and **Environment**. The "Web of Causation" model is particularly suited for accidents because they rarely have a single cause; instead, a multitude of factors interact to produce the unintended injury or damage.

The factors involved in the web of causation for accidents are broadly classified into **Human Factors** and **Environmental Factors**.

#### **1. Human Factors (Host Factors)**
Human failure is responsible for the majority (up to **85-90%**) of accidents. These factors reside within the individual involved (e.g., the driver, the worker).

*   **Physical Factors:**
    *   **Age:** Younger age groups (risk-taking behavior) and the elderly (slower reaction times) are more vulnerable.
    *   **Sex:** Males are generally more frequently involved in accidents than females.
    *   **Medical Conditions:** Sudden illness (e.g., epilepsy), heart attack, or impaired vision while performing a task (like driving).
    *   **Fatigue:** Tiredness significantly slows reaction time and impairs judgment.

*   **Physiological Factors:**
    *   **Experience:** Lack of experience is a major contributor (e.g., new drivers or workers new to a machine).
    *   **Working Hours:** Accident rates tend to rise with longer daily or weekly working hours due to fatigue.
    *   **Time of Day:** Accidents often peak at specific times, such as when fatigue sets in or traffic is highest.

*   **Psychological / Psychosocial Factors:**
    *   **Impulsiveness & Aggressiveness:** "Road rage" or hasty decisions in industrial settings.
    *   **Risk-taking behavior:** Especially prevalent in adolescents and young adults.
    *   **Mental State:** Carelessness, inattentiveness, overconfidence, and slow cerebration (slow thinking).
    *   **Family Dysfunction:** Personal stress from home can distract the individual.
    *   **Emotional Stress:** Anxiety, boredom, or frustration can impair attention.

#### **2. Environmental Factors**
These are external conditions that create a hazardous situation or make an accident more likely to occur.

*   **Relating to the Road/Infrastructure:**
    *   Defective or narrow roads.
    *   Poor lighting (street lights) and lack of familiarity with the route.
    *   Defective layout of crossroads and speed breakers.
    *   Inadequate road signs or marking of danger points.

*   **Relating to the Vehicle/Machine:**
    *   **Old, poorly maintained vehicles:** Brake failures, tyre bursts.
    *   **Lack of Safety Features:** Absence of seat belts, door locks, or laminated windshields.
    *   **Overloading:** Particularly relevant for buses and trucks.
    *   **Unsafe Machines:** In industrial settings, unguarded moving parts contribute to 10-20% of accidents.

*   **General Environment:**
    *   **Weather:** Bad weather conditions like rain, fog, or extreme heat.
    *   **Mixed Traffic:** The simultaneous presence of fast-moving vehicles, slow-moving carts, pedestrians, and animals on the same road (common in developing countries).
    *   **Social Environment:** Inadequate enforcement of existing laws (e.g., speed limits, helmet laws).

#### **3. Precipitating Factors**
These are the immediate triggers or "final straws" that, when combined with the underlying human and environmental factors, lead to the accident.

*   **Alcohol and Drugs:** Impair driving ability, reaction time, and judgment. Alcohol is a direct cause in 30-50% of severe road accidents.
*   **Heightened Emotional Tension:** Acute anger or distress immediately preceding the event.
*   **Speed:** Excessive speed reduces the time available to react to other errors.
*   **Social Pressure:** E.g., peer pressure to drive fast or recklessly while travelling in groups.

>[!Warning] Diagram alert: 
>A flowchart depicting the "Web of Causation of Accidents" showing Human Factors, Environmental Factors, and Precipitating Factors all pointing towards the central event "ACCIDENT".

```mermaid
graph LR
    %% Central Event
    ACCIDENT((ACCIDENT))

    %% Major Categories
    HF[<b>HUMAN FACTORS</b><br/>Responsible for up to 90%<br/>of accidents]
    EF[<b>ENVIRONMENTAL FACTORS</b>]
    PF[<b>PRECIPITATING FACTORS</b>]

    %% Connect Major Categories to Accident
    HF --> ACCIDENT
    EF --> ACCIDENT
    PF --> ACCIDENT

    %% Human Factors Details
    HF_Phys[Physical Factors]
    HF_Psych[Psychosocial Factors]
    HF_Prot[Lack of Body Protection]
    
    HF --> HF_Phys
    HF --> HF_Psych
    HF --> HF_Prot

    HF_Phys --> h1(Age & Sex)
    HF_Phys --> h2(Fatigue)
    HF_Phys --> h3(Medical Conditions<br/>e.g., Heart attack, Impaired vision)

    HF_Psych --> h4(Risk-taking & Impulsiveness)
    HF_Psych --> h5(Lack of Experience)
    HF_Psych --> h6(Defective Judgement/Aggressiveness)
    HF_Psych --> h7(Family Dysfunction)

    HF_Prot --> h8(No Helmets/Seat belts)

    %% Environmental Factors Details
    EF_Road[Relating to Road]
    EF_Veh[Relating to Vehicle]
    EF_Gen[General Environment]

    EF --> EF_Road
    EF --> EF_Veh
    EF --> EF_Gen

    EF_Road --> e1(Defective/Narrow Roads)
    EF_Road --> e2(Poor Lighting)
    EF_Road --> e3(Defective Layout<br/>Cross-roads/Speed breakers)
    EF_Road --> e4(Lack of Familiarity)

    EF_Veh --> e5(Excessive Speed)
    EF_Veh --> e6(Old/Poorly Maintained)
    EF_Veh --> e7(Overloaded Buses)
    EF_Veh --> e8(Low Driving Standards)

    EF_Gen --> e9(Bad Weather)
    EF_Gen --> e10(Mixed Traffic<br/>Pedestrians/Animals)
    EF_Gen --> e11(Inadequate Law Enforcement)

    %% Precipitating Factors Details
    PF --> p1(Alcohol & Drugs)
    PF --> p2(Heightened Emotional Tension)
    PF --> p3(Social Pressure)
    PF --> p4(Special Traffic Conditions)

    %% Styling
    classDef main fill:#f9f,stroke:#333,stroke-width:2px;
    classDef sub fill:#bbf,stroke:#333,stroke-width:1px;
    classDef detail fill:#dfd,stroke:#333,stroke-width:1px;
    
    class ACCIDENT main;
    class HF,EF,PF sub;
    class h1,h2,h3,h4,h5,h6,h7,h8,e1,e2,e3,e4,e5,e6,e7,e8,e9,e10,e11,p1,p2,p3,p4 detail;
```


### **Haddon's Matrix** #pg
While the web of causation explains *why* accidents happen, **[[Web of Causation of Accidents|Haddon's Matrix]]** is a framework used to analyze these factors across three time phases to identify points for intervention:
1.  **Pre-event phase:** Factors determining whether an accident will occur (e.g., alcohol intake, brake maintenance).
2.  **Event phase:** Factors determining the severity of the injury during the crash (e.g., wearing a seatbelt, crash-worthiness of the vehicle).
3.  **Post-event phase:** Factors affecting survival and recovery (e.g., speed of emergency medical services, first aid).

### **Clinical Relevance & Prevention**
Understanding this web allows for a **multisectoral approach** to prevention. We cannot stop accidents just by telling people to "be careful." We must break the links in the web:
*   **Primary Prevention:** Safety education, strict enforcement of laws (helmets, seatbelts, drunk driving), and improving road engineering.
*   **Secondary Prevention:** Early diagnosis and treatment of trauma (Trauma Care Centers).
*   **Tertiary Prevention:** Rehabilitation services for victims to reduce handicap.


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
