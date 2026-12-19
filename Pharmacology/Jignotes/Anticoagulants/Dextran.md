---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 722
---
# Dextran

*Please note: The detailed pharmacology of Dextran as an antithrombotic agent relies on external medical literature and requires independent verification, as the provided texts only broadly classify [[plasma expanders]] alongside anticoagulants and [[antiplatelet drugs]] in the medical curriculum.*

### Overview of Dextran
Dextran is a complex, branched glucan (polysaccharide) synthesized from sucrose by certain lactic-acid bacteria. While traditionally classified as a volume expander or plasma expander, it possesses significant antithrombotic properties and is often discussed alongside anticoagulants and antiplatelet drugs. It is primarily used to decrease blood viscosity, prevent microvascular thrombosis, and expand intravascular volume in states of hypovolemia. 

### Mechanism of Action
Dextran exerts its clinical effects through a dual mechanism, functioning both as a rheologic modifier and a volume expander.

**1. Antithrombotic and Rheologic Effects**
*   **Inhibition of Platelet Aggregation:** It coats the surface of [[platelets]] and vascular endothelium, increasing their electronegative charge and repelling them from one another, thereby reducing platelet adhesiveness.
*   **Reduction of Blood Viscosity:** By preventing the rouleaux formation of [[Red Cells|erythrocytes]] (red blood cell sludging), it improves microcirculation and overall blood flow.
*   **Alteration of Fibrin Clot Structure:** It alters the spatial structure of polymerized [[Coagulation Cascade)|fibrin]], making the resulting thrombus more susceptible to endogenous [[fibrinolysis]].
*   **Decrease in Coagulation Factors:** It causes a hemodilution effect that lowers the circulating concentrations of Factor VIII and [[Platelets\|von Willebrand factor]].

**2. Osmotic Volume Expansion**
*   It acts as a highly hyperosmotic colloidal agent.
*   Draws interstitial fluid into the intravascular space, rapidly expanding [[Blood Volume Measurement|blood volume]].

> [!warning] Diagram Alert
> Flowchart illustrating the dual mechanism of Dextran on volume expansion and platelet inhibition leading to improved microcirculation

### Types of Dextran
Dextran is available in different molecular weights, which determine its primary clinical application.

| Feature | Dextran 40 (Low Molecular Weight) | Dextran 70 (High Molecular Weight) |
| :--- | :--- | :--- |
| **Average Molecular Weight** | 40,000 Daltons | 70,000 Daltons |
| **Primary Clinical Use** | Improving microcirculation, preventing [[thrombosis]] | Prolonged volume expansion in [[hypovolemic shock]] |
| **Osmotic Pull** | Highly active initially, rapid fluid shift | Slower, but more sustained volume effect |
| **Half-life** | Shorter (rapidly filtered by glomeruli) | Longer (slower renal clearance) |

### Clinical Indications
*   **Prophylaxis of [[Deep Vein Thrombosis]] (DVT) and Pulmonary Embolism (PE):** Used in high-risk surgical patients (e.g., orthopedic or gynecological surgeries) to prevent postoperative thromboembolism.
*   **Microsurgery and Vascular Surgery:** Utilized to maintain vascular patency and improve blood flow in newly grafted vessels and microvascular anastomoses.
*   **Hypovolemic Shock:** Used as a temporary plasma expander in acute blood loss, trauma, or burns when whole blood or blood products are not immediately available.

### Adverse Effects
*   **[[Anaphylaxis]]:** Can cause severe, life-threatening allergic reactions known as Dextran-induced anaphylactic reactions (DIAR). This is often mediated by pre-existing IgG antibodies reacting to the dextran molecules. 
    *   *Note: Promit (Dextran 1) can be given beforehand as a hapten to bind these antibodies and prevent severe anaphylaxis.*
*   **Bleeding Diathesis:** Excessive doses can lead to clinically significant bleeding due to impaired platelet function and dilution of [[clotting factors]].
*   **[[Acute Kidney Injury]]:** Particularly with Dextran 40, it can precipitate in the renal tubules, leading to hyperoncotic [[acute renal failure]] (osmotic nephrosis).
*   **Pulmonary Edema:** Due to aggressive volume expansion precipitating [[Heart failure|congestive heart failure]] or fluid overload.

### Contraindications
*   Known hypersensitivity to Dextran preparations.
*   Patients with marked [[Drug Induced Thrombocytopenia|thrombocytopenia]], coagulopathy, or active bleeding.
*   Severe congestive heart failure or pulmonary edema.
*   Significant renal impairment with oliguria or anuria.

### Mnemonic for Dextran
**DEXTRAN**
**D**ecreases blood viscosity
**E**xpands intravascular volume
**X**-outs (inhibits) platelet adhesion
**T**hrombosis prophylaxis (microsurgery/orthopedics)
**R**enal failure risk (osmotic nephrosis)
**A**naphylaxis risk (DIAR)
**N**on-blood plasma expander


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
