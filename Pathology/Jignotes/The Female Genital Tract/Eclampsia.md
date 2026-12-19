---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 831
---

# Eclampsia

*Please note: The provided sources contain limited information on Eclampsia (specifically mentioning it as a toxaemia of pregnancy, and a cause of renal cortical necrosis and DIC). Therefore, to provide a comprehensive response, the detailed pathophysiology, clinical features, and multiorgan pathology included below contain information that is not from your sources and you may want to independently verify that information.*

### Definition and Overview
Eclampsia is an acute and life-threatening obstetrical emergency. It is the most severe clinical manifestation of toxaemia of pregnancy, defined by the new onset of generalized [[seizures]] or convulsions in a pregnant patient who already has [[pre-eclampsia]] (which is characterized by pregnancy-induced [[Systemic hypertension|hypertension]] and [[proteinuria]]). 

### Pathogenesis
The exact etiology remains complex, but it fundamentally involves the following sequence:
*   **Defective Placentation**: Failure of normal trophoblastic invasion of the maternal spiral arteries leads to restricted blood flow and placental ischemia.
*   **Systemic Endothelial Dysfunction**: The ischemic placenta releases circulating vasoactive factors that damage the maternal endothelium globally.
*   **Vasospasm & Coagulopathy**: Widespread vasoconstriction results in severe hypertension and organ hypoperfusion, while endothelial injury promotes a hypercoagulable state.
*   **Cerebral Pathology**: The transition from pre-eclampsia to full-blown Eclampsia is triggered by cerebral vasospasm, focal ischemia, microhaemorrhages, and cerebral edema, ultimately culminating in seizures.

> [!warning] Diagram Alert
> Flowchart showing the pathogenesis of Eclampsia from defective placentation to systemic endothelial dysfunction and cerebral involvement

### Clinical Features
*   **Timing**: Most commonly occurs in the third trimester, during labor, or within the first 48 hours postpartum.
*   **Preceding Signs**: Patients typically present with signs of pre-eclampsia, including severe hypertension, proteinuria, and [[edema]].
*   **Prodromal Symptoms**: Severe headache, visual disturbances (blurring or scotomas), hyperreflexia, and epigastric or right upper quadrant pain (due to liver capsular stretching).
*   **Hallmark Feature**: Sudden onset of tonic-clonic seizures or coma.

### Pathology and Multiorgan Involvement

#### 1. [[Kidney]]
*   **Renal Cortical Necrosis**: Eclampsia and pre-eclampsia are classic causes of this condition, which is characterized by varying degrees of infarction of the renal cortex.
*   **Morphology**: The destruction can range from microscopic foci to massive necrosis where most of the renal cortex is destroyed, though the medulla and a thin subcapsular rim are typically spared. 
*   **Glomerular changes**: Capillary endothelial swelling (glomerular endotheliosis) and fibrin thrombi are commonly seen microscopically.

#### 2. Liver
*   Characterized by periportal coagulative necrosis, fibrin thrombi in the sinusoids, and subcapsular haemorrhages.
*   May rapidly progress to **HELLP Syndrome** (*H*emolysis, *E*levated *L*iver enzymes, *L*ow *P*latelets).

#### 3. Placenta
*   Shows signs of ischemia including multiple infarcts, accelerated villous maturity, and retroplacental hematomas.
*   May be complicated by premature separation of the placenta (abruptio placentae).
*   Other associated inflammatory conditions of the fetal membranes under the umbrella of pregnancy complications can include placentitis and chorioamnionitis.

#### 4. Brain
*   Grossly reveals cerebral edema, generalized congestion, and scattered petechial haemorrhages.
*   Microscopically, there are fibrin thrombi in small vessels and microinfarcts.

### Complications
Eclampsia can lead to catastrophic consequences for both the mother and the fetus. 

*Mnemonic to remember the major complications:* **CRASH**
*   **C**erebral haemorrhage / Coma
*   **R**enal failure (secondary to renal cortical necrosis)
*   **A**bruptio placentae (premature separation of the placenta)
*   **S**evere Disseminated Intravascular Coagulation ([[Disseminated Intravascular Coagulopathy|DIC]]): Severe eclampsia is a major trigger for DIC, leading to widespread microvascular thrombosis and simultaneous consumption of clotting factors, which paradoxically causes severe bleeding.
*   **H**ELLP syndrome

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
