---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 81
---
# Phlebothrombosis

### **Phlebothrombosis (Venous Thrombosis)**

**Phlebothrombosis** refers to the pathologic formation of an intravascular blood clot (thrombus) within a vein. It predominantly occurs in the slow-moving venous circulation and is strongly associated with states of blood stasis and hypercoagulability. 

#### **Etiopathogenesis**
The formation of a venous thrombus is classically governed by the **Virchow Triad**. 
*Mnemonic for Virchow's Triad:* **SHE**
*   **S**tasis (Abnormal blood flow)
*   **H**ypercoagulability
*   **E**ndothelial injury

1. **Stasis of Blood**: The most critical factor in venous thrombosis. Sluggish blood flow allows activated coagulation factors to accumulate and prevents their dilution or clearance by the liver.
   * *Common clinical scenarios:* Prolonged bed rest, immobilization (e.g., long flights), [[atrial fibrillation]], and [[Heart failure|congestive heart failure]].
2. **[[Hypercoagulability]] (Thrombophilia)**: An altered state of blood favoring coagulation.
   * *Primary (Genetic):* Factor V Leiden mutation (most common), Prothrombin gene mutation, Antithrombin III deficiency, Protein C deficiency, Protein S deficiency.
   * *Secondary (Acquired):* Pregnancy, oral contraceptive pills (OCPs), disseminated cancer, severe tissue injury (surgery, fractures, burns), and [[antiphospholipid antibody syndrome]].
3. **Endothelial Injury**: Less prominent in venous thrombosis compared to arterial thrombosis, but can occur secondary to toxins, inflammation, or metabolic products.

> [!warning] Diagram Alert
> A triangular diagram illustrating the components of the Virchow Triad: Endothelial Injury, Abnormal Blood Flow (Stasis), and Hypercoagulability converging to cause Thrombosis

#### **Sites of Involvement**
**Phlebothrombosis** typically involves the veins of the lower extremities but can be classified based on the depth of the affected vessels.

1. **Superficial Venous Thrombosis**
   * **Location:** Usually develops in the saphenous veins when they are dilated and tortuous (varicosities).
   * **Clinical Effects:** Causes local congestion, swelling (edema), pain, and tenderness along the course of the vein.
   * **Complications:** The impaired venous drainage and local edema predispose the overlying skin to infections from minor trauma, frequently leading to the development of **varicose ulcers**. Embolization from superficial veins is extremely rare.
2. **[[Deep Vein Thrombosis]] (DVT)**
   * **Location:** Most commonly occurs in the deep veins of the leg below the knee (e.g., popliteal, femoral, and iliac veins).
   * **Clinical Effects:** May be asymptomatic or present with severe leg swelling, erythema, and a positive Homans sign (calf pain on dorsiflexion of the foot).
   * **Complications:** Deep venous thrombi are highly prone to fragmentation and embolization, making them the primary source of a life-threatening **Pulmonary Embolism**.

#### **Morphology of Venous Thrombi**
Venous thrombi form in sluggish circulation and possess distinct gross and microscopic features.

*   **Gross Appearance:**
    *   They are typically red, gelatinous, soft, and rubbery due to the heavy entrapment of red blood cells (often referred to as red or stasis thrombi).
    *   They tend to take the shape of the vessel or its bifurcation, forming a continuous cast of the lumen.
    *   The dependent portion of the clot often resembles **currant jelly**, while the yellow supernatant (free of red cells) resembles **chicken fat**.
*   **Attachment & Propagation:**
    *   Venous thrombi are usually weakly attached to the vessel wall, which heavily contributes to their tendency to fragment and embolize.
    *   They propagate in the direction of blood flow (i.e., toward the heart). The propagating tail is particularly loose and friable.
*   **Microscopic Appearance:**
    *   They contain **Lines of Zahn** (alternating pale layers of platelets/fibrin and dark layers of red blood cells), though these lines are less prominent than in arterial thrombi because venous thrombi form in lower-pressure, stasis-prone environments.

#### **Arterial vs. Venous Thrombosis**

| Feature | Arterial Thrombus | Venous Thrombus |
| :--- | :--- | :--- |
| **Primary Cause** | Endothelial injury and turbulence. | Stasis and hypercoagulability. |
| **Common Sites** | Coronary, cerebral, and femoral arteries. | Deep veins of the lower extremities. |
| **Gross Appearance** | Pale, dry, firm, and friable (White thrombus). | Red, soft, rubbery, gelatinous (Red thrombus). |
| **Shape** | Usually does not form a perfect cast of the vessel. | Takes the shape of the vessel, forming a cast. |
| **Lines of Zahn** | Highly prominent. | Less prominent. |
| **Vessel Wall Attachment** | Firmly attached to the underlying wall. | Weakly attached (highly prone to embolization). |
| **Direction of Propagation** | Retrograde (against blood flow, toward the heart). | Anterograde (in the direction of blood flow, toward the heart). |

#### **Fate of a Thrombus**
Once a venous thrombus forms, it can undergo one of several pathways over time:

*Mnemonic for Fate of a Thrombus:* **PORE**
*   **P - Propagation**: The thrombus accumulates more platelets and fibrin, extending further along the vessel (growing toward the heart).
*   **O - Organization**: Ingrowth of endothelial cells, smooth muscle cells, and fibroblasts into the fibrin-rich thrombus. This may eventually lead to **recanalization** (formation of new capillary channels within the thrombus to re-establish partial blood flow).
*   **R - Resolution**: Activation of the fibrinolytic system (e.g., Fibrinolytics) may completely digest and dissolve recent/early thrombi. Older thrombi are resistant to lysis.
*   **E - Embolization**: A portion or the entirety of the poorly attached thrombus breaks off and travels through the venous circulation to lodge in the pulmonary arterial tree, resulting in a **Pulmonary Embolism**.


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
