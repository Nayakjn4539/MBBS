---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 619
---

# Protein C

### Overview of Protein C
Protein C is a highly specialized circulating plasma protein that functions as a zymogen (an inactive precursor). Upon activation, it serves as a critical natural anticoagulant and plays a central regulatory role in the blood coagulation cascade. It helps maintain the fluidity of blood by preventing excessive clot formation and actively participating in [[fibrinolysis]] (clot dissolution).

> [!warning] Diagram Alert
> Multidomain structure of Protein C showing the N-terminal GLA domain with bound calcium ions, the central EGF-like domains, and the C-terminal catalytic protease domains

### Structural Organization
Protein C possesses a complex multidomain structure that dictates its ability to bind to [[Cell Membrane|cell membranes]], interact with other proteins, and perform its enzymatic cleavage. 

| Domain | Location | Structural Characteristic & Function |
| :--- | :--- | :--- |
| **GLA domain** | Amino-terminal (NH2-terminal) | Contains specialized gamma-carboxyglutamate residues. These negatively charged residues are essential for binding calcium ions, which subsequently allows the protein to anchor to phospholipid membranes. |
| **EGF-like domains** | Central region | Contains structural folds similar to the [[Lactogenesis\|epidermal growth factor]]. These domains facilitate critical protein-protein interactions. |
| **Catalytic domains** | Carboxyl-terminal (COOH-terminal) | Comprises the active serine protease region (an [[Digestion of Proteins\|endopeptidase]]). This domain executes the actual proteolytic cleavage of target coagulation factors. |

### Synthesis and Post-Translational Modification
*   **Vitamin K Dependency:** The functional maturation of Protein C strictly relies on [[Vitamin K]]. It acts as a necessary cofactor for the post-translational gamma-carboxylation of glutamate residues to form the functional GLA domain. 
*   **Cofactor Synergy:** Protein C does not work efficiently alone. It requires [[Protein S]], another plasma protein that is also a Vitamin K-dependent protein, to act as its physiological cofactor. 

> **Mnemonic:**
> To remember the Vitamin K-dependent proteins involved in [[hemostasis]], remember the year **1972** and the letters **CS**:
> **10** ([[Coagulation Cascade)|Factor X]])
> **9** (Factor IX)
> **7** (Factor VII)
> **2** (Factor II / Prothrombin)
> **C** (Protein C)
> **S** (Protein S)

### Mechanism of Action
1. **Activation:** Protein C circulates in the [[Blood|blood plasma]] in its inactive zymogen form. During the procoagulation phase, excess [[Direct Thrombin Inhibitors\|thrombin]] ultimately converts it into its active enzymatic form, known as Activated Protein C (APC).
2. **Anticoagulation:** Acting as an endopeptidase, APC operates as an extrinsic pathway inhibitor and general coagulation regulator. It proteolytically cleaves and destroys activated [[clotting factors]], abruptly halting the progression of the coagulation cascade.
3. **Clot Dissolution:** Beyond preventing new clot formation, the Protein C pathway also promotes fibrinolysis, encouraging the breakdown of the existing fibrin clot.

### Clinical Significance
*   **Protein C Deficiency:** Genetic mutations or acquired defects leading to decreased levels or dysfunctional Protein C shift the body's balance toward a hypercoagulable state.
*   **[[Thrombosis]]:** The most significant clinical consequence of a defective Protein C pathway is an increased risk of spontaneous and recurrent thrombosis (abnormal blood clot formation inside the [[blood vessels]]).
*   **Acquired Defects:** Because of its reliance on Vitamin K, patients on [[Vitamin K antagonists]] (e.g., [[Warfarin Sodium\|warfarin]]) or those with severe [[Chronic Liver Disease|liver disease]] (impaired [[plasma protein synthesis]]) will experience a secondary decline in functional Protein C levels.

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
