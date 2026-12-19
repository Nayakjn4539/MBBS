---
status: pending
tags: []
subject: Physiology
topic: Blood And Plasma Proteins
up: 407
---

# Plasma Proteins

[[Plasma]] is the fluid component of [[blood]], constituting approximately 55% of the total [[Blood Volume Measurement|blood volume]]. It contains water and dissolved solid particles, the most functionally significant of which are the plasma proteins. The majority of plasma proteins, with the notable exception of [[immunoglobulins]], are synthesized in the liver.

### Major Types of Plasma Proteins
There are three major classes of plasma proteins: [[albumin]], globulins, and [[fibrinogen]].

#### 1. Albumin
*   **Structure:** Ellipsoid in shape.
*   **Function:** It is the most abundant plasma protein and is primarily responsible for maintaining the oncotic pressure (colloid osmotic pressure) of the blood. 
*   **Carrier Role:** Acts as a carrier for various hydrophobic substances, including free [[fatty acids]], [[bilirubin]], and [[heme]] (forming methemalbumin when hemopexin binding capacity is saturated).

#### 2. Globulins
*   **Types:** Divided into alpha, beta, and gamma fractions.
*   **Function:** Primarily involved in immunity and transport mechanisms.
*   **Gamma Globulins:** These are the [[antibodies]] circulating in the plasma. They mediate [[humoral immunity]] and are responsible for protecting the body against extracellular pathogens and their toxic products. Unlike other plasma proteins, they are produced by plasma cells (derived from [[B lymphocytes]]) rather than the liver.

#### 3. Fibrinogen
*   **Structure:** Highly elongated and fibrillar in shape.
*   **Function:** Essential for blood coagulation (hemostasis). During the final steps of the coagulation cascade, fibrinogen is converted into a stable fibrin thread by the action of [[Direct Thrombin Inhibitors|thrombin]], creating a localized blood clot.
*   **Hemodynamics:** Due to its fibrillar structure, fibrinogen contributes more to blood viscosity than albumin.

### Other Important Plasma Proteins
*   **Prothrombin:** Another critical clotting factor present in plasma that is cleaved into active thrombin to mediate blood clotting.
*   **Haptoglobin:** A protein that binds free [[hemoglobin]] released during intravascular hemolysis to safely transport it to the liver for degradation.
*   **Hemopexin:** A glycoprotein that binds free heme in the plasma to prevent oxidative damage and conserve iron.
*   **Hormone-Binding Proteins:** Examples include [[thyroxine-binding globulin]] and thyroxine-binding prealbumin, which transport [[thyroid hormones]], as well as proteins that transport circulating steroid hormones.
*   **Acute-Phase Proteins:** Synthesized and secreted into the plasma in response to stressful stimuli and systemic inflammation.

> [!warning] Diagram Alert
> Flowchart demonstrating the synthesis of major plasma proteins in the liver vs. gamma globulins in plasma cells, and their respective target functions in the bloodstream

### Core Functions of Plasma Proteins
*Mnemonic for functions of plasma proteins: **COVIT***
*   **C - [[Coagulation]]:** Mediated by fibrinogen, prothrombin, and other circulating [[clotting factors]].
*   **O - Oncotic Pressure:** Primarily maintained by albumin to regulate fluid balance between intra- and extra-vascular spaces.
*   **V - Viscosity:** Plasma proteins account for roughly 50% of blood viscosity, heavily influenced by the elongated shape of fibrinogen.
*   **I - Immunity:** Antibodies (gamma globulins) form the basis of humoral immunity.
*   **T - Transport:** Carrier proteins shuttle lipids, vitamins, hormones, and free hemoglobin/heme safely through the aqueous plasma.

### Difference Between Plasma and Serum
When blood is drawn and allowed to clot, the remaining cell-free fluid is called serum. Understanding the difference is crucial for interpreting hematological laboratory results.

| Feature | Plasma | Serum |
| :--- | :--- | :--- |
| **Definition** | Fluid portion of un-clotted, anti-coagulated blood. | Fluid remaining after whole blood is allowed to clot. |
| **Fibrinogen** | Present in normal quantities. | Absent (consumed during clot formation). |
| **Clotting Factors** | Contains all inactive clotting factors. | Lacks factors II, V, and VIII. |
| **[[Serotonin]] Content** | Normal baseline levels. | Higher levels (released from breakdown of [[platelets]] during clotting). |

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
