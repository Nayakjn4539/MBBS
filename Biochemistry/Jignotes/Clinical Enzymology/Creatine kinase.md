---
status: pending
tags: []
subject: Biochemistry
topic: Clinical Enzymology
up: 135
---

# Creatine kinase

### Creatine Kinase (CK) / [[Creatine kinase|Creatine Phosphokinase]] (CPK)

Creatine kinase (CK), widely known as creatine phosphokinase (CPK), is an essential intracellular enzyme involved in cellular energy metabolism. It is a highly specific biomarker extensively used in clinical enzymology to detect tissue damage in the [[heart]], skeletal muscle, and brain.

#### Catalytic Reaction and Physiological Role
CK catalyzes the reversible transfer of a high-energy phosphate group. This reaction is known as the **Lohmann's reaction**.
*   **Reaction:** Creatine + [[Adenosine triphosphate]] (ATP) ⇌ [[Creatine Phosphate|Phosphocreatine]] + Adenosine diphosphate (ADP)
*   **Function:** Phosphocreatine (or creatine phosphate) serves as an intracellular buffer for ATP and acts as a rapid energy shuttle. It provides an immediate source of high-energy phosphates to regenerate ATP from [[Adenosine Diphosphate\|ADP]] during bursts of muscle contraction or acute energy demands in the brain.

> [!warning] Diagram Alert
> flowchart showing the interconversion of creatine and phosphocreatine catalyzed by creatine kinase using ATP and ADP

#### [[Enzyme|Isoenzymes]] of Creatine Kinase
Creatine kinase is a dimeric protein made up of two distinct types of polypeptide subunits: 
*   **M subunit** (Muscle type)
*   **B subunit** (Brain type)

These two subunits combine to generate three major functional isoenzymes found in the [[cytoplasm]].

| Isoenzyme | Subunit Composition | Major Tissue Localization | Electrophoretic Mobility | Primary Diagnostic Importance (Elevated in) |
| :--- | :--- | :--- | :--- | :--- |
| **CK1** | BB | Brain | Fastest (towards anode) | Neurological injury, Cerebrovascular accidents |
| **CK2** | MB | Heart (Cardiac tissue) | Intermediate | Myocardial infarction (Heart attacks) |
| **CK3** | MM | Skeletal muscle, Heart | Slowest (towards cathode) | [[Muscular dystrophy]], Myopathy, Muscle injury |

*Mnemonic for Electrophoretic Mobility:* 
**B**rain goes **B**riskly (Fastest: CK-BB), **M**uscle **M**oves **M**inimal (Slowest: CK-MM).

#### Atypical Variants of Creatine Kinase
Aside from the three classic cytosolic forms, two atypical variants are clinically recognized:
1.  **Macro-CK**: Formed by the aggregation of the CK-BB isoenzyme with [[immunoglobulins]], typically [[IgG]].
2.  **Mitochondrial CK (CK-Mi)**: Located on the exterior surface of the inner mitochondrial membrane; it is involved in coupling mitochondrial [[Oxidative Phosphorylation|oxidative phosphorylation]] with the generation of cytoplasmic phosphocreatine.

#### Clinical Significance of Creatine Kinase

**1. Myocardial Infarction (MI)**
The measurement of CK and its isoenzyme CK-MB is a cornerstone in the diagnosis and monitoring of myocardial infarction.
*   **Early Marker:** CK is one of the earliest marker enzymes to elevate in the blood following an acute myocardial infarction. 
*   **Timeline:** 
    *   *Starts to rise:* 4 to 6 hours after the onset of chest pain.
    *   *Peak value:* Reached within 24 to 30 hours.
    *   *Return to baseline:* Rapidly returns to normal levels (within 2-3 days) if there is no further coronary damage.
*   **Diagnostic Specificity:** Since cardiac tissue is the only tissue that possesses a significant proportion of the mixed MB isoenzyme, elevated CK-MB is highly specific for heart muscle damage.

> [!warning] Diagram Alert
> Line graph showing the temporal pattern of serum CK-MB and Total CK levels rising, peaking, and falling over time in patients with acute myocardial infarction

**2. Skeletal Muscle Diseases**
Damage to skeletal muscles results in the massive release of CK3 (MM) into the bloodstream.
*   Marked elevations are characteristic of **[[Muscular dystrophies]]** (e.g., [[Duchenne muscular dystrophy]]).
*   Elevated levels are also seen in cases of myositis, [[rhabdomyolysis]], severe physical exertion, and crush injuries.

**3. Central Nervous System Disorders**
Elevations in CK1 (BB) are relatively rare in adult peripheral blood due to the blood-brain barrier but have clinical value in specific populations.
*   **Neonatal Care:** Elevated in neonates with damaged brain tissue or in very low birth weight newborns.
*   **Adults:** Can be elevated after severe cerebrovascular accidents (stroke) or brain trauma.

**4. Other Clinical Conditions**
*   **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]:** Mild to moderate rises in total CK are frequently observed.
*   **Lack of Hemolysis Interference:** Unlike [[Lactate dehydrogenase]] (LDH), CK is **not** present in [[Red Cells|erythrocytes]] (RBCs). Therefore, CK estimations are uniquely reliable and not falsely elevated by sample hemolysis.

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
