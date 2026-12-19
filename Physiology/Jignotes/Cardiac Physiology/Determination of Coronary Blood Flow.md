---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 212
---

# Determination of Coronary Blood Flow

**Normal Values:**
At rest, normal coronary blood flow in humans is approximately **250 mL/min**, which accounts for about **5% of the total [[cardiac output]]**.

The determination of coronary blood flow can be broadly classified into **direct methods** and **indirect methods**.

> [!warning] Diagram Alert
> Flowchart detailing the classification of methods for determining coronary blood flow including Direct, Indirect, and Radionuclide techniques

#### 1. Direct Method
*   **Electromagnetic flow meter**: This method involves placing an electromagnetic flow meter directly around or in the coronary artery to measure the flow of blood.
    *   *Usage:* Primarily used in experimental animal models and in human patients undergoing open-heart surgery.

#### 2. Indirect Methods

**A. [[Fick Principle]] / Kety Method**
The Fick principle states that the amount of a substance taken up by an organ in a unit of time is equal to the arteriovenous difference in the concentration of that substance multiplied by the blood flow.
*   *Procedure:* The subject inhales a mixture of air and an inert gas, typically [[nitrous oxide]] ($N_2O$), until the gas is distributed within the tissues according to its partition coefficient.
*   *Sampling:* Arterial blood is collected from any peripheral artery, and venous blood is collected via a catheter inserted into the coronary sinus. This assumes that the $N_2O$ content of coronary venous blood is representative of the entire myocardial effluent.
*   *Calculation:* 
    *   **Blood Flow = (Amount of substance taken by organ in unit time) / (Arterio-venous difference of the substance)**.

**B. [[Radionuclide Imaging]]**
Techniques utilizing radionuclides and chest radiation detectors are used to study regional blood flow in the heart and to detect areas of myocardial ischemia and [[Myocardial Infarction)|myocardial infarction]].
*   **Thallium-201 (${}^{201}Tl$):** This isotope is pumped into cardiac muscle cells via the [[Na+-K+ ATPase]] pump, equilibrating with the intracellular $K^+$ pool. 
    *   *Application:* Its distribution is directly proportional to myocardial blood flow. It is often administered shortly after exercise to detect areas of myocardial ischemia, which present as areas of low uptake.
*   **Technetium-99m stannous pyrophosphate (${}^{99m}Tc-PYP$):** Selectively taken up by damaged or dead tissue. 
    *   *Application:* Identifies areas of myocardial infarction, which stand out as highlighted "hot spots" on scintigrams of the chest.

**C. Coronary Angiography with Xenon-133 Washout**
*   *Procedure:* A radiopaque contrast medium is injected into the coronary arteries to initially outline their distribution via radiographs.
*   *Measurement:* An angiographic camera is replaced with a scintillation camera, and the washout of the injected radioisotope Xenon-133 (${}^{133}Xe$) is measured to provide a highly detailed analysis of local coronary blood flow.

***

**Mnemonic to remember the methods of Coronary Blood Flow Determination:**
**F E A R**
*   **F** - Fick principle (Kety method)
*   **E** - Electromagnetic flow meter
*   **A** - Angiography (with Xenon-133 washout)
*   **R** - Radionuclides (Thallium-201, Technetium-99m)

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
