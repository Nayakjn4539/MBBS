---
status: pending
tags: []
subject: Obstetrics
topic: Vomiting In Pregnancy
up: 96
Date: 2026-12-14
Time: 23:23
video link:
---
# Emesis Gravidarum
## Definition and Clinical Features
**Emesis gravidarum**, commonly known as **morning sickness** or **simple vomiting of pregnancy**, is a mild, physiological type of nausea and vomiting related to the pregnant state.
*   **Prevalence**: It is highly common in early pregnancy, affecting approximately 50% of pregnant women, and is widely considered a routine **symptom of pregnancy**.
*   **Timing**: Patients typically experience nausea and occasional sickness upon rising in the morning, although it can occur at any other time of the day.
*   **Characteristics of Vomitus**: The vomitus is usually small in volume and appears clear or bile-stained.
*   **Impact on Health**: Unlike its severe counterpart (**[[hyperemesis gravidarum]]**), simple vomiting does *not* impair the mother's overall health, nor does it restrict her normal, day-to-day activities.
*   **Resolution**: The symptoms typically resolve spontaneously, with or without medical intervention, by the **12th to 14th week of pregnancy**.
### Etiology and Pathophysiology
The exact etiology is poorly understood and multifactorial, but it is primarily driven by the altered hormonal milieu of early pregnancy.
*   **[[Human chorionic gonadotropin]] (hCG)**: High circulating serum levels are strongly associated with the initiation of symptoms.
*   **[[Estrogen]]**: Elevated levels during early pregnancy contribute to the manifestation.
*   **Altered Immunological States**: Changes in the maternal immune system are considered responsible for triggering the condition.
*   **Neurogenic Factors**: Psychological and neurogenic elements likely aggravate the state once vomiting begins.
### Exacerbating Factors
Certain obstetric conditions and gastrointestinal issues can exacerbate the symptoms of nausea and vomiting in pregnancy:
*   **Multiple gestation** (due to exaggerated hormone levels)
*   **[[Hydatidiform mole]]** (due to abnormally high hCG levels)
*   **Heartburn** and acid reflux
### Management
The primary goal of management is to provide symptomatic relief and prevent the progression to severe dehydration or starvation. 
#### 1. General Measures and Dietary Modifications
*   **Assurance**: It is crucial to reassure the patient that this is a normal physiological process that will subside as the pregnancy progresses.
*   **Dietary Changes**: 
    *   Consuming dry carbohydrates, such as dry toast or biscuits, especially upon waking up.
    *   Eating frequent, small meals to avoid an empty stomach.
    *   Strict avoidance of fatty, fried, and spicy foods.
*   **Hydration**: The patient should be advised to maintain adequate hydration by taking plenty of fluids (at least 2.5 Liters in 24 hours), including clear fluids and fruit juices.
#### 2. Pharmacological Management
If simple dietary and lifestyle modifications fail to control the symptoms, medical therapy is indicated.
*   **First-Line Therapy**: A combination of **[[doxylamine]]** and **[[Vitamin B6|pyridoxine]]** (Vitamin B6) is considered the first-line pharmacotherapy for nausea and vomiting of pregnancy.
*   **Alternative Antiemetics**:
    *   **Trifluoperazine** (Espazine): 1 mg administered twice daily.
    *   **[[Phenobarbitone]]**: 30-60 mg tablet taken at bedtime.

> [!warning] Diagram Alert
> Flowchart illustrating the step-wise management of emesis gravidarum, progressing from patient reassurance and dietary modifications to the initiation of first-line pharmacotherapy (doxylamine and pyridoxine) and alternative antiemetics

**Mnemonic to remember the management of Emesis Gravidarum:** 
**DREAM**
*   **D**ietary changes (dry toast/biscuits, small frequent meals)
*   **R**eassurance (explain the self-limiting nature of the condition)
*   **E**mpty stomach avoidance (keep snacking)
*   **A**void fatty and spicy foods
*   **M**edications (**Doxylamine**, **Pyridoxine**, **Trifluoperazine**, **Phenobarbitone**)
---
```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
