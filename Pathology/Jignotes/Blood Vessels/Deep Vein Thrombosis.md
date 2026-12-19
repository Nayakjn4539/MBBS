---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 380
---

# Deep Vein Thrombosis

### Deep Vein Thrombosis (DVT)

Deep Vein Thrombosis (DVT) is a highly significant hemodynamic and vascular disorder characterized by the formation of an intravascular solid mass (thrombus) within the deep venous system. It represents a primary component of venous thromboembolic disease and is the foremost precursor to life-threatening [[Pulmonary Embolism   (Concept chapter Lung)|pulmonary embolism]]. 

> [!warning] Diagram Alert
> Flowchart detailing the progression of venous stasis to deep vein thrombosis, and subsequent embolization to the pulmonary arterial tree

#### Common Anatomical Sites
*   **Lower Extremities:** DVT most commonly involves the deep veins of the legs (e.g., femoral vein and iliac vein), accounting for approximately 90% of all cases. 
*   **Other Sites:** Less frequent locations include the periprostatic venous plexus in males, pelvic veins in females, and areas adjacent to severe intra-abdominal infections (such as [[acute appendicitis]], [[peritonitis]], [[acute salpingitis]], or pelvic abscesses).

#### Pathogenesis and Risk Factors
The pathogenesis of DVT is classically dictated by three primary abnormalities in normal hemostasis, collectively known as Virchow's triad.

> **Mnemonic for Virchow's Triad:** **SHE**
> *   **S**tasis of blood flow
> *   **H**ypercoagulability
> *   **E**ndothelial injury

1.  **Venous stasis or Turbulence:** Sluggish blood flow is a major trigger for venous thrombi. Common causes include prolonged bed rest, immobilization, and [[atrial fibrillation]].
2.  **[[Hypercoagulability]]:** 
    *   *Primary (Inherited):* Mutations such as Factor V Leiden, increased prothrombin synthesis, or antithrombin III deficiency.
    *   *Secondary (Acquired):* Advanced malignancy (often disseminated cancer), [[antiphospholipid antibody syndrome]], pregnancy, and the use of oral contraceptives.
3.  **Endothelial injury:** Vascular damage resulting from surgery, severe burns, trauma, or local inflammation.

#### Morphological Features
**Gross Pathology:**
*   The affected veins may appear macroscopically normal or can be visibly distended and firm.
*   The thrombus is typically dark red, soft, and gelatinous.
*   It forms a cast of the vessel and characteristically extends and propagates in the direction of blood flow (towards the heart). 
*   Because they form in a sluggish venous environment, lines of Zahn (alternating pale layers of platelets/fibrin and dark layers of red cells) are generally less prominent or completely absent.

**Microscopic Pathology:**
*   A venous thrombus is constituted predominantly by red blood cells with a relatively lower proportion of [[Coagulation Cascade)|fibrin]].
*   The thrombus attaches to the vessel wall, inciting an inflammatory and reparative response beginning from the tunica intima.
*   This response features infiltration by mononuclear inflammatory cells and active fibroblastic proliferation extending into the substance of the thrombus.
*   **Fate:** Over time, the thrombus may undergo complete resolution or organization, eventually leaving behind a thick-walled fibrous vein.

#### Comparison of Arterial vs. Venous Thrombi

| Feature | Arterial Thrombi | Venous Thrombi (DVT) |
| :--- | :--- | :--- |
| **Primary Pathogenesis** | Endothelial injury or turbulent blood flow | Venous stasis |
| **Direction of Progression** | Grows in a retrograde direction from the point of attachment | Extends in the direction of blood flow |
| **Vessel Occlusion** | Often mural (does not completely occlude the lumen) | Invariably occlusive |
| **Gross Appearance** | Grey-white, friable, with prominent lines of Zahn | Dark red, with less prominent or absent lines of Zahn |
| **Microscopic Composition**| High proportion of fibrin and [[platelets]] | Predominantly red blood cells and less fibrin |

#### Clinical Consequences and Complications
*   **Pulmonary Embolism (PE):** This is the most critical and frequently fatal complication of DVT. Fragmented thrombi detach from the deep veins, travel through progressively larger systemic veins to the right side of the heart, and subsequently slam into the pulmonary arterial vasculature. More than 95% of pulmonary emboli originate from deep vein thrombi in the lower extremities.
*   **Local Ischemic/Congestive Effects:** Complete venous occlusion leads to localized swelling, severe oedema, skin ulceration, and pain distal to the obstruction. 

#### Laboratory Diagnosis
*   **D-dimer test:** Evaluating the blood for D-dimer (a cross-linked fibrin degradation product) is a critical non-invasive diagnostic step. Assays such as the [[enzyme-linked immunosorbent assay]] (ELISA) or latex agglutination tests are widely used. A negative highly sensitive ELISA for D-dimer is an excellent tool for the exclusion of Deep Vein Thrombosis.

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
