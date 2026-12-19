---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 86
---

# Fat Embolism

Fat embolism is a distinct type of [[embolism]] defined as the obstruction of arterioles and capillaries by circulating fat globules, which may or may not be accompanied by bone marrow elements. While the presence of fat emboli in the circulation is a frequent complication of severe trauma, only a small percentage of patients develop the full-blown, life-threatening clinical symptom complex known as [[Fat Embolism Syndrome]] (FES). 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of fat embolism from bone fracture to systemic vascular occlusion

#### Etiology of Fat Embolism
The causes of fat embolism can be broadly classified into traumatic and non-traumatic categories.

| Traumatic Causes | Non-Traumatic Causes |
| :--- | :--- |
| Fracture of long bones (e.g., femur, tibia) with embolization of fatty marrow | Extensive burns |
| Extensive trauma to soft tissue or laceration of adipose tissue | [[Acute pancreatitis]] |
| Vigorous [[cardiopulmonary resuscitation]] (CPR) | [[Diabetes mellitus]] and [[fatty liver]] |
| Orthopaedic surgical procedures and concussions of bones | Sickle cell anaemia |
| Injury to pelvic fatty tissue during puerperium | [[Decompression sickness]] |
| | Introduction of extrinsic fat or oils into the body |

#### Pathogenesis
The precise mechanism of fat embolism involves a combination of mechanical obstruction and biochemical injury:
*   **Mechanical Obstruction:** Following trauma, rupture of venules at the site of injury allows fat globules and bone marrow elements to enter the bloodstream. These liquid emboli travel through the venous system and primarily occlude the [[pulmonary circulation]] (causing pulmonary hypoxia) or pass through to the systemic circulation (occluding microvessels in the brain, kidneys, and other organs). 
*   **Cellular Aggregation:** The circulating fat globules promote rapid [[Platelets|platelet aggregation]] and red blood cell aggregation (RBC aggregation) around the lipid core, severely compounding the localized [[hypoxia]] of the affected tissues.

#### Clinical Features: Fat Embolism Syndrome (FES)
Patients are typically asymptomatic for 1 to 3 days post-injury before presenting with a sudden onset of symptoms. The clinical manifestations of FES form a classic triad, supplemented by prominent haematological findings:
*   **Respiratory Distress:** Results from pulmonary microvascular occlusion, presenting with tachypnoea, dyspnoea, and severe hypoxia.
*   **Neurological Abnormalities:** Due to systemic embolization to the cerebral microcirculation, causing irritability, restlessness, delirium, convulsions, and progressing to [[coma]].
*   **Dermatological/Hematological Signs:**
    *   **Petechial rash:** Commonly seen on the skin, mucous membranes, or serosal surfaces. This arises due to severe [[Drug Induced Thrombocytopenia|thrombocytopenia]] resulting from massive platelet consumption around the fat globules.
    *   **[[Definition and Classification of Anemia|Anaemia]]:** Caused by a combination of RBC aggregation and subsequent microangiopathic haemolysis.

> **Mnemonic for Fat Embolism Syndrome:** 
> *Remember the **FAT BAT** crashing into the patient!*
> **F** - **F**racture (Usually of long bones)
> **A** - **A**ltered mental status (Neurological signs)
> **T** - **T**hrombocytopenia / **T**achypnoea
> **B** - **B**reathing problems (Hypoxia)
> **A** - **A**naemia (Microangiopathic haemolysis)
> **T** - **T**rauma history

#### Laboratory Diagnosis and Morphology
Routine tissue processing cannot be used to demonstrate fat emboli because fat is completely dissolved and washed away by organic solvents (like alcohol and xylene) used during standard paraffin embedding. 

*   **Frozen Section:** To visually confirm the presence of intravascular fat globules, fresh unfixed tissue must be processed using a frozen section technique.
*   **[[Mycobacterial Arthritis#Special Stains|Special Stains]] for Fat:** Once the frozen section is obtained, specific lipid-soluble dyes are applied. These include:
    *   **Sudan III** and **Sudan IV**
    *   **Sudan black**
    *   **Oil red O**
    *   **Osmic acid** (which acts as both a fixative and a stain, turning fat black)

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
---
