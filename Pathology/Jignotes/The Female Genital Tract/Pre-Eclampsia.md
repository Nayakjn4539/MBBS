---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 830
---

# Pre-Eclampsia

*Clinical Note: While the provided sources identify pre-eclampsia and [[eclampsia]] as obstetric emergencies associated with toxaemia of pregnancy that lead to [[proteinuria]], renal cortical necrosis, and disseminated intravascular coagulation, the detailed pathogenesis and multi-organ morphological features discussed below are drawn from standard medical pathology outside the given sources. Independent verification of this external information is recommended.*

### Definition and Overview

**Pre-eclampsia** is a systemic, pregnancy-specific syndrome characterized by the new onset of [[Systemic hypertension|hypertension]] and proteinuria (with or without pathological edema), typically manifesting after 20 weeks of gestation. It is classically categorized under toxaemia of pregnancy. 

**Eclampsia** is the severe and life-threatening progression of this condition, defined by the development of generalized [[seizures]] or [[coma]] in a patient with pre-existing pre-eclampsia.

---

### Aetiopathogenesis

The exact etiology of pre-eclampsia remains complex, but the fundamental defect lies in the placenta and abnormal maternal-fetal vascular interactions. 

1. **Abnormal Trophoblastic Invasion**: In normal pregnancy, fetal cytotrophoblast cells invade the maternal spiral arteries, destroying their muscular walls to create low-resistance, high-capacity vessels. In pre-eclampsia, this invasion is incomplete.
2. **Placental Hypoxia**: Because the spiral arteries retain their thick, muscular walls, maternal blood flow to the placenta is restricted, leading to severe placental ischemia and [[hypoxia]].
3. **Release of Anti-angiogenic Factors**: The ischemic placenta releases circulating anti-angiogenic factors (e.g., **sFlt-1** and **endoglin**) into the maternal bloodstream.
4. **Systemic Endothelial Dysfunction**: These circulating factors cause widespread maternal endothelial injury, leading to vasoconstriction, increased vascular permeability, and an imbalance in coagulation pathways.
5. **Microthrombi Formation**: Endothelial damage promotes a prothrombotic state, which can culminate in widespread microthrombi and severe complications like disseminated intravascular coagulation (DIC).

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of pre-eclampsia from abnormal trophoblast invasion and placental hypoxia to systemic endothelial dysfunction and multiorgan damage

---

### Morphological Changes (Pathology)

Systemic [[Pathogenesis of Atherosclerosis|endothelial dysfunction]] leads to widespread pathological changes across multiple maternal organs:

#### 1. Placenta
*   **Gross**: Shows multiple placental infarcts, exaggerated ischemic changes, and retroplacental hematomas.
*   **Microscopy**: 
    *   Fibrinoid necrosis of decidual vessels.
    *   Acute atherosis (lipid-laden macrophages in the walls of necrotic vessels).
    *   Premature aging of chorionic villi (syncytial knots).

#### 2. [[Kidney]]
*   **Microscopy**: 
    *   **Glomerular endotheliosis**: Marked swelling of endothelial cells leading to obliteration of the glomerular capillary lumens.
    *   Fibrin thrombi may be seen in the glomeruli.
*   **Advanced Lesions**: Obstruction of microcirculation can lead to extensive infarction of the renal cortex, clinically known as renal cortical necrosis. This destroys most of the renal cortex while sparing the medulla.

#### 3. Liver
*   **Gross**: Subcapsular hemorrhages which, if severe, can lead to hepatic rupture.
*   **Microscopy**: Periportal hemorrhages and fibrin deposition in the Space of Disse, accompanied by ischemic necrosis of hepatocytes.

#### 4. Brain
*   Particularly involved in eclampsia.
*   **Gross/Microscopy**: Cerebral edema, microinfarcts, and petechial hemorrhages due to microthrombi and endothelial damage.

---

### Clinical Features

*   **Hypertension**: Blood pressure > 140/90 mm Hg (usually the first sign).
*   **Proteinuria**: Excess protein excretion in urine due to glomerular damage.
*   **Edema**: Non-dependent edema (e.g., face, hands) due to increased vascular permeability and loss of plasma proteins.
*   **Neurological Symptoms**: Visual disturbances, severe headaches, and hyperreflexia (warning signs of impending eclampsia).

**Funny & Easy-to-Remember Mnemonic:**
To remember the classic triad of Pre-Eclampsia, remember **PRE**:
*   **P**roteinuria
*   **R**ising blood pressure (Hypertension)
*   **E**dema

---

### Complications

Pre-eclampsia and eclampsia are major obstetrical emergencies that can trigger catastrophic secondary cascades:

1. **Renal Cortical Necrosis**: Complete destruction of the renal cortex leading to acute [[Acute renal failure|renal failure]].
2. **Disseminated Intravascular Coagulation (DIC)**: Severe eclampsia causes systemic microvascular thrombosis and simultaneous consumption of clotting factors, leading to widespread bleeding.
3. **[[Abruptio Placentae]]**: Premature separation of the placenta due to retroplacental hemorrhage.
4. **[[HELLP Syndrome]]**: A severe variant characterized by:
   *   **H**emolysis (Microangiopathic hemolytic anemia)
   *   **E**levated **L**iver enzymes (Ischemic liver damage)
   *   **L**ow **P**latelets (Consumption due to microthrombi)

---

### Differentiating Pre-Eclampsia and Eclampsia

| Feature | Pre-Eclampsia | Eclampsia |
| :--- | :--- | :--- |
| **Blood Pressure** | Elevated (>140/90 mm Hg) | Markedly elevated |
| **Proteinuria** | Present | Present |
| **Central Nervous System** | Headaches, visual changes | Generalized seizures or coma |
| **Organ Damage** | Mild to moderate | Severe (High risk of [[Disseminated Intravascular Coagulopathy\|DIC]] and renal cortical necrosis) |
| **Prognosis** | Monitored carefully, delivery is curative | Immediate life-threatening medical emergency |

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
